// TC-46 to TC-50 — Security and cross-cutting tests
import { describe, it, expect } from 'vitest';
import request from 'supertest';
import { app, loginAs, getCsrf, CITIZEN, OFFICER } from './helpers.js';

describe('Security Controls', () => {

  // TC-46: State-changing request without CSRF token returns 403
  it('TC-46: POST without X-CSRF-Token returns 403', async () => {
    const { cookie } = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app)
      .post('/api/auth/logout')
      .set('Cookie', cookie)
      // No X-CSRF-Token header
      .send({});
    expect(res.status).toBe(403);
  });

  // TC-47: Citizen cannot access officer queue
  it('TC-47: Citizen accessing officer queue returns 403', async () => {
    const { cookie } = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app).get('/api/applications/queue').set('Cookie', cookie);
    expect(res.status).toBe(403);
  });

  // TC-48: Officer from wrong department cannot act on out-of-scope application
  it('TC-48: Officer from wrong department cannot review application in another department', async () => {
    // Submit a certificate request (Document module)
    const citizenSession = await loginAs(CITIZEN.email, CITIZEN.password);
    const svcRes = await request(app).get('/api/services/CERTIFICATE_REQUEST');
    const certSvcId = svcRes.body.service.id;

    const draftRes = await request(app)
      .post('/api/applications')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ serviceId: certSvcId, formData: { certificateType: 'Cross-dept test', purpose: 'Security test' } });
    const appId = draftRes.body.application.id;

    await request(app)
      .post(`/api/applications/${appId}/submit`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({});

    // Business officer tries to review a Document-module application
    const businessOfficerSession = await loginAs(OFFICER.email, OFFICER.password); // officer.business
    const reviewRes = await request(app)
      .post(`/api/applications/${appId}/review`)
      .set('Cookie', businessOfficerSession.cookie)
      .set('X-CSRF-Token', businessOfficerSession.csrfToken)
      .send({ action: 'START_REVIEW' });

    expect(reviewRes.status).toBe(403);
  });

  // TC-49: Response headers include security-relevant fields (Helmet)
  it('TC-49: Response headers include X-Content-Type-Options (Helmet active)', async () => {
    const res = await request(app).get('/api/health');
    expect(res.headers['x-content-type-options']).toBe('nosniff');
  });

  // TC-50: Invalid status transitions are blocked
  it('TC-50: DRAFT → APPROVED transition is rejected', async () => {
    const citizenSession = await loginAs(CITIZEN.email, CITIZEN.password);
    const officerSession = await loginAs(OFFICER.email, OFFICER.password);

    const svcRes = await request(app).get('/api/services/NEW_BUSINESS_REGISTRATION');
    const serviceId = svcRes.body.service.id;

    const draftRes = await request(app)
      .post('/api/applications')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ serviceId, formData: { businessName: 'Invalid Transition Test' } });
    const appId = draftRes.body.application.id;
    // Application is DRAFT — trying to APPROVE directly should fail
    const approveRes = await request(app)
      .post(`/api/applications/${appId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'APPROVE' });
    // Should be 400 (invalid transition) or 403 (not in queue statuses)
    expect([400, 403]).toContain(approveRes.status);
  });
});
