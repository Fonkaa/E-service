import dotenv from 'dotenv';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.join(__dirname, '../../.env') });

export const env = {
  nodeEnv: process.env.NODE_ENV || 'development',
  port: Number(process.env.PORT || 4000),
  databaseUrl: process.env.DATABASE_URL || '',
  sessionSecret: process.env.SESSION_SECRET || 'dev-session-secret-change-me',
  frontendUrl: process.env.FRONTEND_URL || 'http://localhost:5173',
  uploadDir: process.env.UPLOAD_DIR || 'uploads',
  generatedDir: process.env.GENERATED_DIR || 'generated',
  appPublicUrl: process.env.APP_PUBLIC_URL || 'http://localhost:5173',
};

export function assertEnv() {
  if (!env.databaseUrl) {
    throw new Error('DATABASE_URL is required. Set it in backend/.env (Neon PostgreSQL).');
  }
}
