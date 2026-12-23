import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import cookieParser from 'cookie-parser';
import session from 'express-session';
import connectPgSimple from 'connect-pg-simple';
import { env } from './config/env.js';
import { prisma } from './lib/prisma.js';
import { attachSessionUser } from './middleware/auth.js';
import { csrfTokenHandler, ensureCsrfSecret, verifyCsrf } from './middleware/csrf.js';
import { apiLimiter } from './middleware/rateLimits.js';
import { errorHandler, notFoundHandler } from './middleware/errorHandler.js';

import authRoutes from './routes/auth.routes.js';
import servicesRoutes from './routes/services.routes.js';
import applicationsRoutes from './routes/applications.routes.js';
import paymentsRoutes from './routes/payments.routes.js';
import notificationsRoutes from './routes/notifications.routes.js';
import adminRoutes from './routes/admin.routes.js';
import verifyRoutes from './routes/verify.routes.js';

const PgSession = connectPgSimple(session);

export function createApp() {
  const app = express();

  app.set('trust proxy', 1);
  app.use(
    helmet({
      crossOriginResourcePolicy: { policy: 'cross-origin' },
    }),
  );
  app.use(
    cors({
      origin: env.frontendUrl,
      credentials: true,
    }),
  );
  app.use(express.json({ limit: '2mb' }));
  app.use(express.urlencoded({ extended: true }));
  app.use(cookieParser());
  app.use(apiLimiter);

  app.use(
    session({
      store: new PgSession({
        conString: env.databaseUrl,
        tableName: 'session',
        createTableIfMissing: true,
      }),
      name: 'connect.sid',
      secret: env.sessionSecret,
      resave: false,
      saveUninitialized: false,
      cookie: {
        httpOnly: true,
        // Vite proxies /api in development so the cookie is same-site.
        sameSite: 'lax',
        secure: env.nodeEnv === 'production',
        maxAge: 1000 * 60 * 60 * 8,
      },
    }),
  );

  app.use(ensureCsrfSecret);
  app.use(attachSessionUser);

  app.get('/api/health', (_req, res) => {
    res.json({
      ok: true,
      service: 'Adama E-Government Service Platform API',
      mode: 'academic-prototype',
    });
  });

  app.get('/api/csrf', csrfTokenHandler);

  // CSRF for state-changing API routes
  app.use('/api', (req, res, next) => {
    if (req.path === '/csrf' || req.path === '/health') return next();
    return verifyCsrf(req, res, next);
  });

  app.use('/api/auth', authRoutes);
  app.use('/api/services', servicesRoutes);
  app.use('/api/applications', applicationsRoutes);
  app.use('/api/payments', paymentsRoutes);
  app.use('/api/notifications', notificationsRoutes);
  app.use('/api/admin', adminRoutes);
  app.use('/api/verify', verifyRoutes);

  // Generated documents are served ONLY through the authenticated,
  // permission-checked download endpoint (SYS-NFR-020 / SYS-INT-006):
  // GET /api/applications/:id/issued-document/download

  app.use(notFoundHandler);
  app.use(errorHandler);

  return app;
}

export { prisma };
