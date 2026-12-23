// tests/helpers.js — shared test utilities
import request from 'supertest';
import { createApp } from '../src/app.js';
import { prisma } from '../src/lib/prisma.js';

export const app = createApp();

/** Obtain a live session cookie + CSRF token for a known demo account. */
export async function loginAs(email, password) {
  // 1. Fetch CSRF token
  const csrfRes = await request(app).get('/api/csrf');
  const csrfToken = csrfRes.body.csrfToken;
  const sessionCookie = csrfRes.headers['set-cookie']?.[0] ?? '';

  // 2. Login
  const loginRes = await request(app)
    .post('/api/auth/login')
    .set('Cookie', sessionCookie)
    .set('X-CSRF-Token', csrfToken)
    .send({ email, password });

  if (loginRes.status !== 200) {
    throw new Error(`Login failed for ${email}: ${JSON.stringify(loginRes.body)}`);
  }

  // Merge both Set-Cookie headers (session gets a new cookie on login)
  const allCookies = [
    ...(csrfRes.headers['set-cookie'] ?? []),
    ...(loginRes.headers['set-cookie'] ?? []),
  ].map((c) => c.split(';')[0]);

  const cookieHeader = [...new Set(allCookies)].join('; ');
  return { cookie: cookieHeader, csrfToken, user: loginRes.body.user };
}

/** Create a fresh CSRF + session cookie pair (no login). */
export async function getCsrf() {
  const res = await request(app).get('/api/csrf');
  const cookie = (res.headers['set-cookie'] ?? []).map((c) => c.split(';')[0]).join('; ');
  return { cookie, csrfToken: res.body.csrfToken };
}

export { prisma };

export const ADMIN    = { email: 'admin@adama-egov.local',            password: 'Admin123!' };
export const CITIZEN  = { email: 'citizen@adama-egov.local',          password: 'Citizen123!' };
export const OFFICER  = { email: 'officer.business@adama-egov.local', password: 'Officer123!' };
export const DEPT_HEAD = { email: 'head.business@adama-egov.local',   password: 'Officer123!' };
