import { assertEnv, env } from './config/env.js';
import { createApp } from './app.js';

assertEnv();
const app = createApp();

app.listen(env.port, () => {
  console.log(`Adama E-Gov API listening on http://localhost:${env.port}`);
  console.log('Academic prototype — sample data and simulated payments only.');
});
