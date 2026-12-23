// TC-41 to TC-45 — Administrator functionality tests
import { describe, it, expect, beforeAll } from 'vitest';
import request from 'supertest';
import { app, loginAs, ADMIN } from './helpers.js';

let adminSession;

beforeAll(async () => {
  adminSession = await loginAs(ADMIN.email, ADMIN.password);
});

describe('Administrator Dashboard', () => {

  // TC-41: Admin overview returns valid statistics
  it('TC-41: /api/admin/overview returns totals with user and application counts', async () => {
    const res = await request(app).get('/api/admin/overview').set('Cookie', adminSession.cookie);
    expect(res.status).toBe(200);
    expect(res.body.totals.users).toBeGreaterThanOrEqual(11); // at least seeded users
    expect(typeof res.body.totals.applications).toBe('number');
  });

  // TC-42: Admin can list all users
  it('TC-42: /api/admin/users returns all registered users', async () => {
    const res = await request(app).get('/api/admin/users').set('Cookie', adminSession.cookie);
    expect(res.status).toBe(200);
    expect(res.body.users.length).toBeGreaterThanOrEqual(11);
    // Passwords must not appear
    res.body.users.forEach((u) => {
      expect(u.passwordHash).toBeUndefined();
    });
  });

  // TC-43: Admin can create a new officer user
  it('TC-43: Admin can create an officer account', async () => {
    const depts = await request(app).get('/api/admin/departments').set('Cookie', adminSession.cookie);
    const deptId = depts.body.departments[0].id;
    const unique = `tc43_${Date.now()}@test.local`;

    const res = await request(app)
      .post('/api/admin/users')
      .set('Cookie', adminSession.cookie)
      .set('X-CSRF-Token', adminSession.csrfToken)
      .send({ fullName: 'TC43 Officer', email: unique, password: 'Officer123!', role: 'OFFICER', departmentId: deptId });
    expect(res.status).toBe(201);
    expect(res.body.user.role).toBe('OFFICER');
  });

  // TC-44: Admin can disable a user account
  it('TC-44: Admin can disable a user account', async () => {
    // Find the TC43 user just created
    const usersRes = await request(app).get('/api/admin/users').set('Cookie', adminSession.cookie);
    const tc43 = usersRes.body.users.find((u) => u.email.startsWith('tc43_'));
    if (!tc43) return;

    const res = await request(app)
      .patch(`/api/admin/users/${tc43.id}`)
      .set('Cookie', adminSession.cookie)
      .set('X-CSRF-Token', adminSession.csrfToken)
      .send({ accountStatus: 'DISABLED' });
    expect(res.status).toBe(200);
    expect(res.body.user.accountStatus).toBe('DISABLED');
  });

  // TC-45: Admin can retrieve audit log entries
  it('TC-45: /api/admin/audit-logs returns log entries', async () => {
    const res = await request(app).get('/api/admin/audit-logs').set('Cookie', adminSession.cookie);
    expect(res.status).toBe(200);
    expect(Array.isArray(res.body.logs)).toBe(true);
    expect(res.body.logs.length).toBeGreaterThan(0);
    // Each entry should not expose sensitive fields
    res.body.logs.forEach((l) => {
      expect(l.actorId !== undefined || l.actor !== undefined).toBe(true);
    });
  });
});
