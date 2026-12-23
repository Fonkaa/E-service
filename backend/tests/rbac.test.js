// TC-09 to TC-13 — Role-Based Access Control tests
import { describe, it, expect } from 'vitest';
import request from 'supertest';
import { app, loginAs, getCsrf, CITIZEN, OFFICER, ADMIN } from './helpers.js';

describe('Role-Based Access Control', () => {

  // TC-09: Citizen cannot call officer review endpoint
  it('TC-09: Citizen attempting officer action receives 403', async () => {
    const { cookie, csrfToken } = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app)
      .post('/api/applications/nonexistent-id/review')
      .set('Cookie', cookie)
      .set('X-CSRF-Token', csrfToken)
      .send({ action: 'APPROVE' });
    expect(res.status).toBe(403);
  });

  // TC-10: Unauthenticated access to protected route returns 401
  it('TC-10: Unauthenticated access to /api/applications/mine returns 401', async () => {
    const res = await request(app).get('/api/applications/mine');
    expect(res.status).toBe(401);
  });

  // TC-11: Citizen cannot access admin endpoint
  it('TC-11: Citizen accessing /api/admin/users returns 403', async () => {
    const { cookie } = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app).get('/api/admin/users').set('Cookie', cookie);
    expect(res.status).toBe(403);
  });

  // TC-12: Officer cannot access admin endpoint
  it('TC-12: Officer accessing /api/admin/users returns 403', async () => {
    const { cookie } = await loginAs(OFFICER.email, OFFICER.password);
    const res = await request(app).get('/api/admin/users').set('Cookie', cookie);
    expect(res.status).toBe(403);
  });

  // TC-13: Admin can access admin overview
  it('TC-13: Admin can access /api/admin/overview', async () => {
    const { cookie } = await loginAs(ADMIN.email, ADMIN.password);
    const res = await request(app).get('/api/admin/overview').set('Cookie', cookie);
    expect(res.status).toBe(200);
    expect(res.body.totals).toBeDefined();
  });
});
