import { Router } from 'express';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth } from '../middleware/auth.js';
import {
  authenticateUser,
  registerCitizen,
  sanitizeUser,
  updateProfile,
} from '../shared/auth/auth.service.js';
import {
  loginSchema,
  parseOrThrow,
  profileSchema,
  registerSchema,
} from '../shared/auth/auth.validation.js';
import { prisma } from '../lib/prisma.js';
import { authLimiter } from '../middleware/rateLimits.js';

const router = Router();

router.post(
  '/register',
  authLimiter,
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(registerSchema, req.body);
    const user = await registerCitizen({
      ...data,
      phone: data.phone || null,
      ipAddress: req.ip,
    });
    req.session.userId = user.id;
    req.session.role = user.role;
    req.session.fullName = user.fullName;
    req.session.email = user.email;
    req.session.departmentId = user.departmentId;
    res.status(201).json({ user });
  }),
);

router.post(
  '/login',
  authLimiter,
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(loginSchema, req.body);
    const user = await authenticateUser({ ...data, ipAddress: req.ip });
    req.session.userId = user.id;
    req.session.role = user.role;
    req.session.fullName = user.fullName;
    req.session.email = user.email;
    req.session.departmentId = user.departmentId;
    res.json({ user });
  }),
);

router.post(
  '/logout',
  requireAuth,
  asyncHandler(async (req, res) => {
    req.session.destroy(() => {
      res.clearCookie('connect.sid');
      res.json({ ok: true });
    });
  }),
);

router.get(
  '/me',
  requireAuth,
  asyncHandler(async (req, res) => {
    const user = await prisma.user.findUnique({
      where: { id: req.session.userId },
      include: { department: true },
    });
    if (!user) return res.status(401).json({ error: 'Session invalid' });
    res.json({ user: sanitizeUser(user) });
  }),
);

router.patch(
  '/me',
  requireAuth,
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(profileSchema, req.body);
    const user = await updateProfile(req.session.userId, data);
    req.session.fullName = user.fullName;
    res.json({ user });
  }),
);

export default router;
