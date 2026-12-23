import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['tests/**/*.test.js'],
    testTimeout: 30000,          // 30s per test – enough for Neon cold-start latency
    hookTimeout: 60000,          // 60s for beforeAll setup (runs full app lifecycle)
    maxConcurrency: 1,           // run sequentially – tests share the live Neon database
    pool: 'forks',
    poolOptions: { forks: { singleFork: true } },
    globals: false,
    environment: 'node',
    reporter: ['verbose'],
    outputFile: { json: 'tests/results.json' },
  },
});
