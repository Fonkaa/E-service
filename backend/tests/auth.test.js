// TC-01 to TC-08 — Authentication tests
import { describe, it, expect, beforeAll } from 'vitest';
import request from 'supertest';
import { app, getCsrf, loginAs, CITIZEN, ADMIN, OFFICER } from './helpers.js';

describe('Authentication', () => {

  // TC-01: Health check
  it('TC-01: GET /api/health returns ok', async () => {
    const res = await request(app).get('/api/health');
    expect(res.status).toBe(200);
    expect(res.body.ok).toBe(true);
  });

  // TC-02: Citizen registration (new unique email)
  it('TC-02: POST /api/auth/register creates a citizen account', async () => {
    const { cookie, csrfToken } = await getCsrf();
    const unique = `tc02_${Date.now()}@test.local`;
    const res = await request(app)
      .post('/api/auth/register')
      .set('Cookie', cookie)
      .set('X-CSRF-Token', csrfToken)
      .send({ fullName: 'TC02 User', email: unique, password: 'Password123!', phone: '+251911000001' });
    expect(res.status).toBe(201);
    expect(res.body.user.role).toBe('CITIZEN');
    expect(res.body.user.email).toBe(unique);
  });

  // TC-03: Duplicate email is rejected
  it('TC-03: Duplicate email returns 409', async () => {
    const { cookie, csrfToken } = await getCsrf();
    const res = await request(app)
      .post('/api/auth/register')
      .set('Cookie', cookie)
      .set('X-CSRF-Token', csrfToken)
      .send({ fullName: 'Dup', email: CITIZEN.email, password: 'Password123!' });
    expect(res.status).toBe(409);
  });

  // TC-04: Valid citizen login returns 200 and session cookie
  it('TC-04: Citizen login succeeds with correct credentials', async () => {
    const { user, cookie } = await loginAs(CITIZEN.email, CITIZEN.password);
    expect(user.role).toBe('CITIZEN');
    expect(cookie).toMatch(/connect\.sid/);
  });

  // TC-05: Invalid password returns 401
  it('TC-05: Wrong password returns 401', async () => {
    const { cookie, csrfToken } = await getCsrf();
    const res = await request(app)
      .post('/api/auth/login')
      .set('Cookie', cookie)
      .set('X-CSRF-Token', csrfToken)
      .send({ email: CITIZEN.email, password: 'wrongpassword' });
    expect(res.status).toBe(401);
  });

  // TC-06: GET /api/auth/me returns current user after login
  it('TC-06: /api/auth/me returns the authenticated user', async () => {
    const { cookie } = await loginAs(CITIZEN.email, CITIZEN.password);
    const res = await request(app).get('/api/auth/me').set('Cookie', cookie);
    expect(res.status).toBe(200);
    expect(res.body.user.role).toBe('CITIZEN');
  });

  // TC-07: /api/auth/me returns 401 without a session
  it('TC-07: /api/auth/me returns 401 for unauthenticated request', async () => {
    const res = await request(app).get('/api/auth/me');
    expect(res.status).toBe(401);
  });

  // TC-08: Logout invalidates the session
  it('TC-08: Logout invalidates the session', async () => {
    const { cookie, csrfToken } = await loginAs(CITIZEN.email, CITIZEN.password);
    const logoutRes = await request(app)
      .post('/api/auth/logout')
      .set('Cookie', cookie)
      .set('X-CSRF-Token', csrfToken);
    expect(logoutRes.status).toBe(200);
    // Using the same cookie after logout should return 401
    const meRes = await request(app).get('/api/auth/me').set('Cookie', cookie);
    expect(meRes.status).toBe(401);
  });
});
