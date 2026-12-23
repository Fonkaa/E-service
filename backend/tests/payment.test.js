// TC-33 to TC-37 — Simulated payment and tax tests
import { describe, it, expect, beforeAll } from 'vitest';
import request from 'supertest';
import { app, loginAs, CITIZEN } from './helpers.js';

let citizenSession;
let applicationId;

beforeAll(async () => {
  citizenSession = await loginAs(CITIZEN.email, CITIZEN.password);

  // Create and submit a business registration (has a sample fee)
  const svcRes = await request(app).get('/api/services/NEW_BUSINESS_REGISTRATION');
  const serviceId = svcRes.body.service.id;

  const draftRes = await request(app)
    .post('/api/applications')
    .set('Cookie', citizenSession.cookie)
    .set('X-CSRF-Token', citizenSession.csrfToken)
    .send({ serviceId, formData: { businessName: 'Pay Test Biz', businessType: 'Retail' } });

  applicationId = draftRes.body.application.id;

  await request(app)
    .post(`/api/applications/${applicationId}/submit`)
    .set('Cookie', citizenSession.cookie)
    .set('X-CSRF-Token', citizenSession.csrfToken)
    .send({});
});

describe('Simulated Payments', () => {

  // TC-33: Citizen can make a simulated service fee payment
  it('TC-33: Citizen can record a simulated service fee payment', async () => {
    const res = await request(app)
      .post('/api/payments/service-fee')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ applicationId, simulatedMethod: 'SIMULATED_CARD' });
    expect(res.status).toBe(201);
    expect(res.body.payment.status).toBe('COMPLETED');
    expect(res.body.payment.paymentType).toBe('SERVICE_FEE');
    expect(res.body.payment.transactionRef).toMatch(/^PAY-/);
    // Receipt note must flag it as simulated
    expect(res.body.payment.receiptNote).toContain('Simulated');
  });

  // TC-34: Idempotent: second payment for same application returns existing payment
  it('TC-34: Second payment attempt for the same application returns existing COMPLETED payment', async () => {
    const res = await request(app)
      .post('/api/payments/service-fee')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ applicationId, simulatedMethod: 'SIMULATED_CARD' });
    expect(res.status).toBe(201);
    // Same transactionRef as before — idempotent
    const listRes = await request(app).get('/api/payments/mine').set('Cookie', citizenSession.cookie);
    const paymentsForApp = listRes.body.payments.filter((p) => p.applicationId === applicationId);
    expect(paymentsForApp.length).toBe(1);
  });

  // TC-35: Citizen can view their tax obligations
  it('TC-35: GET /api/payments/tax-obligations returns sample obligations', async () => {
    const res = await request(app)
      .get('/api/payments/tax-obligations')
      .set('Cookie', citizenSession.cookie);
    expect(res.status).toBe(200);
    expect(Array.isArray(res.body.obligations)).toBe(true);
    // The notice field is present to warn of sample data
    expect(res.body.notice).toBeTruthy();
  });

  // TC-36: Citizen can pay a tax obligation
  it('TC-36: Citizen can record a simulated tax payment', async () => {
    const oblRes = await request(app)
      .get('/api/payments/tax-obligations')
      .set('Cookie', citizenSession.cookie);
    const unpaid = oblRes.body.obligations.find((o) => o.status === 'UNPAID');
    if (!unpaid) return; // Skip if already paid by a previous test run

    const payRes = await request(app)
      .post('/api/payments/tax')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ taxObligationId: unpaid.id });
    expect(payRes.status).toBe(201);
    expect(payRes.body.payment.paymentType).toBe('TAX');
    expect(payRes.body.payment.status).toBe('COMPLETED');

    // Verify obligation is now PAID
    const afterRes = await request(app)
      .get('/api/payments/tax-obligations')
      .set('Cookie', citizenSession.cookie);
    const paidObl = afterRes.body.obligations.find((o) => o.id === unpaid.id);
    expect(paidObl.status).toBe('PAID');
  });

  // TC-37: Tax payment on already-paid obligation returns 400
  it('TC-37: Paying an already-PAID obligation returns 400', async () => {
    const oblRes = await request(app)
      .get('/api/payments/tax-obligations')
      .set('Cookie', citizenSession.cookie);
    const paid = oblRes.body.obligations.find((o) => o.status === 'PAID');
    if (!paid) return; // No paid obligation yet

    const res = await request(app)
      .post('/api/payments/tax')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ taxObligationId: paid.id });
    expect(res.status).toBe(400);
  });
});
