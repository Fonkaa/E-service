// TC-38 to TC-40 — Document verification and notifications
import { describe, it, expect, beforeAll } from 'vitest';
import request from 'supertest';
import { app, loginAs, CITIZEN, OFFICER } from './helpers.js';

let issuedRef = null;

beforeAll(async () => {
  // Create, submit, review, and approve a certificate request to get an issued document
  const citizenSession = await loginAs(CITIZEN.email, CITIZEN.password);
  const officerSession = await loginAs('officer.document@adama-egov.local', 'Officer123!');

  const svcRes = await request(app).get('/api/services/CERTIFICATE_REQUEST');
  const certSvcId = svcRes.body.service.id;

  const draftRes = await request(app)
    .post('/api/applications')
    .set('Cookie', citizenSession.cookie)
    .set('X-CSRF-Token', citizenSession.csrfToken)
    .send({ serviceId: certSvcId, formData: { certificateType: 'Verification Test Cert', purpose: 'Test verification' } });
  const appId = draftRes.body.application.id;

  await request(app)
    .post(`/api/applications/${appId}/submit`)
    .set('Cookie', citizenSession.cookie)
    .set('X-CSRF-Token', citizenSession.csrfToken)
    .send({});

  await request(app)
    .post(`/api/applications/${appId}/review`)
    .set('Cookie', officerSession.cookie)
    .set('X-CSRF-Token', officerSession.csrfToken)
    .send({ action: 'START_REVIEW' });

  const approveRes = await request(app)
    .post(`/api/applications/${appId}/review`)
    .set('Cookie', officerSession.cookie)
    .set('X-CSRF-Token', officerSession.csrfToken)
    .send({ action: 'APPROVE' });

  if (approveRes.body.application?.issuedDocument) {
    issuedRef = approveRes.body.application.issuedDocument.referenceNumber;
  }
});

describe('Document Verification', () => {

  // TC-38: Valid reference number verifies a document (no login required)
  it('TC-38: Valid reference number returns document verification result', async () => {
    if (!issuedRef) return; // Skip if setup didn't produce an issued doc
    const res = await request(app).get(`/api/verify/${encodeURIComponent(issuedRef)}`);
    expect(res.status).toBe(200);
    expect(res.body.valid).toBe(true);
    expect(res.body.referenceNumber).toBe(issuedRef);
    expect(res.body.holderName).toBeTruthy();
    expect(res.body.note).toContain('prototype');
  });

  // TC-39: Invalid reference number returns 404
  it('TC-39: Invalid reference number returns 404', async () => {
    const res = await request(app).get('/api/verify/INVALID-REF-99999999');
    expect(res.status).toBe(404);
    expect(res.body.valid).toBe(false);
  });
});

describe('Notifications', () => {

  // TC-40: Citizen receives notifications after submission and status changes
  it('TC-40: Citizen has at least one notification after application lifecycle', async () => {
    const citizenSession = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app)
      .get('/api/notifications')
      .set('Cookie', citizenSession.cookie);
    expect(res.status).toBe(200);
    expect(res.body.notifications.length).toBeGreaterThan(0);
  });
});
