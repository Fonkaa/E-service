// TC-17 to TC-32 — Application lifecycle tests
import { describe, it, expect, beforeAll } from 'vitest';
import request from 'supertest';
import { app, loginAs, prisma, CITIZEN, OFFICER, DEPT_HEAD } from './helpers.js';

let citizenSession;
let officerSession;
let deptHeadSession;
let serviceId;
let applicationId;

beforeAll(async () => {
  citizenSession  = await loginAs(CITIZEN.email,    CITIZEN.password);
  officerSession  = await loginAs(OFFICER.email,    OFFICER.password);
  deptHeadSession = await loginAs(DEPT_HEAD.email,  DEPT_HEAD.password);

  // Resolve NEW_BUSINESS_REGISTRATION service ID
  const svcRes = await request(app).get('/api/services/NEW_BUSINESS_REGISTRATION');
  serviceId = svcRes.body.service.id;
});

describe('Application Lifecycle — New Business Registration', () => {

  // TC-17: Citizen can create a draft application
  it('TC-17: Citizen can create a draft application', async () => {
    const res = await request(app)
      .post('/api/applications')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ serviceId, formData: { businessName: 'TC Test Business', businessType: 'General' } });
    expect(res.status).toBe(201);
    expect(res.body.application.status).toBe('DRAFT');
    applicationId = res.body.application.id;
  });

  // TC-18: Citizen can update draft form data
  it('TC-18: Citizen can update the draft application', async () => {
    const res = await request(app)
      .patch(`/api/applications/${applicationId}`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ formData: { businessName: 'TC Updated Business', businessType: 'Retail', ownerFullName: 'Test Owner', businessAddress: 'Adama', contactPhone: '+251900000099' } });
    expect(res.status).toBe(200);
    expect(res.body.application.formData.businessName).toBe('TC Updated Business');
  });

  // TC-19: Citizen can submit the application
  it('TC-19: Citizen can submit the application', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/submit`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({});
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('SUBMITTED');
    expect(res.body.application.referenceNumber).toMatch(/^APP-\d{4}-\d{6}$/);
  });

  // TC-20: Citizen cannot approve an application (blocked at API layer)
  it('TC-20: Citizen attempting APPROVE action receives 403', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ action: 'APPROVE' });
    expect(res.status).toBe(403);
  });

  // TC-21: Citizen can see their own application list
  it('TC-21: GET /api/applications/mine returns the submitted application', async () => {
    const res = await request(app)
      .get('/api/applications/mine')
      .set('Cookie', citizenSession.cookie);
    expect(res.status).toBe(200);
    const found = res.body.applications.find((a) => a.id === applicationId);
    expect(found).toBeDefined();
    expect(found.status).toBe('SUBMITTED');
  });

  // TC-22: Citizen cannot access another citizen's application
  it('TC-22: Citizen A cannot read Citizen B\'s application', async () => {
    // Create a second citizen
    const { getCsrf } = await import('./helpers.js');
    const { cookie: c2, csrfToken: csrf2 } = await getCsrf();
    const unique = `tc22_${Date.now()}@test.local`;
    await request(app).post('/api/auth/register')
      .set('Cookie', c2).set('X-CSRF-Token', csrf2)
      .send({ fullName: 'TC22', email: unique, password: 'Password123!' });
    const { cookie: citizen2Cookie } = await loginAs(unique, 'Password123!');
    const res = await request(app)
      .get(`/api/applications/${applicationId}`)
      .set('Cookie', citizen2Cookie);
    expect([403, 404]).toContain(res.status);
  });

  // TC-23: Officer can see submitted application in queue
  it('TC-23: Officer can see the application in the queue', async () => {
    const res = await request(app)
      .get('/api/applications/queue')
      .set('Cookie', officerSession.cookie);
    expect(res.status).toBe(200);
    const found = res.body.applications.find((a) => a.id === applicationId);
    expect(found).toBeDefined();
  });

  // TC-24: Officer can set application to Under Review
  it('TC-24: Officer can start review (SUBMITTED → UNDER_REVIEW)', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'START_REVIEW' });
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('UNDER_REVIEW');
  });

  // TC-25: Request correction requires a reason
  it('TC-25: REQUEST_CORRECTION without reason returns 400', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'REQUEST_CORRECTION', note: '' });
    expect(res.status).toBe(400);
  });

  // TC-26: Officer can request correction with a reason
  it('TC-26: Officer can request correction with a written reason', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'REQUEST_CORRECTION', note: 'Please provide a valid address' });
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('CORRECTION_REQUESTED');
    expect(res.body.application.correctionNote).toBeTruthy();
  });

  // TC-27: Citizen can resubmit after correction request
  it('TC-27: Citizen can resubmit a correction-requested application', async () => {
    // Update form data first
    await request(app)
      .patch(`/api/applications/${applicationId}`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ formData: { businessName: 'TC Corrected Business', businessAddress: '123 Main St, Adama', businessType: 'Retail', ownerFullName: 'Test Owner', contactPhone: '+251900000099' } });

    const res = await request(app)
      .post(`/api/applications/${applicationId}/submit`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({});
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('RESUBMITTED');
  });

  // TC-28: Officer takes resubmitted application for review again
  it('TC-28: Officer starts review of resubmitted application', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'START_REVIEW' });
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('UNDER_REVIEW');
  });

  // TC-29: Officer approves application → COMPLETED with issued document
  it('TC-29: Officer approves application, system generates output and sets COMPLETED', async () => {
    const res = await request(app)
      .post(`/api/applications/${applicationId}/review`)
      .set('Cookie', officerSession.cookie)
      .set('X-CSRF-Token', officerSession.csrfToken)
      .send({ action: 'APPROVE' });
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('COMPLETED');
    expect(res.body.application.issuedDocument).toBeDefined();
    expect(res.body.application.businessRecord).toBeDefined();
    // Business record uses the corrected BRN- prefix
    expect(res.body.application.businessRecord.registrationNumber).toMatch(/^BRN-/);
  });

  // TC-30: Completed application appears with issued document in citizen list
  it('TC-30: Citizen sees COMPLETED application with issued document in My Applications', async () => {
    const res = await request(app)
      .get(`/api/applications/${applicationId}`)
      .set('Cookie', citizenSession.cookie);
    expect(res.status).toBe(200);
    expect(res.body.application.status).toBe('COMPLETED');
    expect(res.body.application.issuedDocument.referenceNumber).toBeTruthy();
  });
});

describe('Application Lifecycle — Rejection flow', () => {
  let rejectAppId;

  it('TC-31: Officer can reject an application with a written reason', async () => {
    // Create + submit a fresh application for rejection
    const svcRes = await request(app).get('/api/services/LAND_INFORMATION_REQUEST');
    const landSvcId = svcRes.body.service.id;

    const draftRes = await request(app)
      .post('/api/applications')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ serviceId: landSvcId, formData: { parcelId: 'ADM-PARCEL-001', purpose: 'Test', requesterContact: 'Test' } });
    rejectAppId = draftRes.body.application.id;

    await request(app)
      .post(`/api/applications/${rejectAppId}/submit`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({});

    // Need a land officer session
    const landOfficerSession = await loginAs('officer.land@adama-egov.local', 'Officer123!');

    await request(app)
      .post(`/api/applications/${rejectAppId}/review`)
      .set('Cookie', landOfficerSession.cookie)
      .set('X-CSRF-Token', landOfficerSession.csrfToken)
      .send({ action: 'START_REVIEW' });

    const rejectRes = await request(app)
      .post(`/api/applications/${rejectAppId}/review`)
      .set('Cookie', landOfficerSession.cookie)
      .set('X-CSRF-Token', landOfficerSession.csrfToken)
      .send({ action: 'REJECT', note: 'Parcel information incomplete' });

    expect(rejectRes.status).toBe(200);
    expect(rejectRes.body.application.status).toBe('REJECTED');
    expect(rejectRes.body.application.rejectionReason).toBe('Parcel information incomplete');
  });

  // TC-32: Reject without reason returns 400
  it('TC-32: REJECT without reason returns 400', async () => {
    // Create + submit a fresh application
    const svcRes = await request(app).get('/api/services/CERTIFICATE_REQUEST');
    const certSvcId = svcRes.body.service.id;

    const draftRes = await request(app)
      .post('/api/applications')
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({ serviceId: certSvcId, formData: { certificateType: 'Sample', purpose: 'Test' } });
    const appId = draftRes.body.application.id;

    await request(app)
      .post(`/api/applications/${appId}/submit`)
      .set('Cookie', citizenSession.cookie)
      .set('X-CSRF-Token', citizenSession.csrfToken)
      .send({});

    const docOfficer = await loginAs('officer.document@adama-egov.local', 'Officer123!');

    await request(app)
      .post(`/api/applications/${appId}/review`)
      .set('Cookie', docOfficer.cookie)
      .set('X-CSRF-Token', docOfficer.csrfToken)
      .send({ action: 'START_REVIEW' });

    const badReject = await request(app)
      .post(`/api/applications/${appId}/review`)
      .set('Cookie', docOfficer.cookie)
      .set('X-CSRF-Token', docOfficer.csrfToken)
      .send({ action: 'REJECT', note: '' });

    expect(badReject.status).toBe(400);
  });
});
