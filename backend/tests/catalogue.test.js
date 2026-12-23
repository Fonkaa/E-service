// TC-14 to TC-16 — Service Catalogue tests
import { describe, it, expect } from 'vitest';
import request from 'supertest';
import { app } from './helpers.js';

describe('Service Catalogue', () => {

  // TC-14: Public catalogue returns all enabled services
  it('TC-14: GET /api/services returns all enabled services (unauthenticated)', async () => {
    const res = await request(app).get('/api/services');
    expect(res.status).toBe(200);
    expect(Array.isArray(res.body.services)).toBe(true);
    expect(res.body.services.length).toBeGreaterThan(0);
    expect(res.body.notice).toBeTruthy(); // sample-data notice present
  });

  // TC-15: Four priority service codes are present
  it('TC-15: The four D11 priority services exist in the catalogue', async () => {
    const res = await request(app).get('/api/services');
    const codes = res.body.services.map((s) => s.code);
    expect(codes).toContain('NEW_BUSINESS_REGISTRATION');
    expect(codes).toContain('LAND_INFORMATION_REQUEST');
    expect(codes).toContain('JOB_SEEKER_REGISTRATION');
    expect(codes).toContain('CERTIFICATE_REQUEST');
  });

  // TC-16: Service detail returns correct data
  it('TC-16: GET /api/services/NEW_BUSINESS_REGISTRATION returns service details', async () => {
    const res = await request(app).get('/api/services/NEW_BUSINESS_REGISTRATION');
    expect(res.status).toBe(200);
    expect(res.body.service.code).toBe('NEW_BUSINESS_REGISTRATION');
    expect(res.body.service.department).toBeDefined();
    expect(res.body.service.isEnabled).toBe(true);
  });
});
