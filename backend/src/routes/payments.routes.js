import { Router } from 'express';
import { z } from 'zod';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth, requireRoles } from '../middleware/auth.js';
import { parseOrThrow } from '../shared/auth/auth.validation.js';
import {
  listAllPayments,
  listUserPayments,
  payServiceFee,
  payTaxObligation,
} from '../shared/payments/payment.service.js';
import { prisma } from '../lib/prisma.js';

const router = Router();

router.use(requireAuth);

router.get(
  '/mine',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const payments = await listUserPayments(req.user.id);
    res.json({
      payments,
      notice: 'All payments in this prototype are simulated sample transactions.',
    });
  }),
);

router.post(
  '/service-fee',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        applicationId: z.string().min(1),
        simulatedMethod: z.string().default('SIMULATED_CARD'),
      }),
      req.body,
    );
    const payment = await payServiceFee({
      applicationId: data.applicationId,
      payerId: req.user.id,
      simulatedMethod: data.simulatedMethod,
      ipAddress: req.ip,
    });
    res.status(201).json({ payment });
  }),
);

router.get(
  '/tax-obligations',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const obligations = await prisma.taxObligation.findMany({
      where: { userId: req.user.id },
      include: { payment: true },
      orderBy: { dueDate: 'asc' },
    });
    res.json({
      obligations,
      notice:
        'Sample tax records only. Not connected to any official tax authority or real assessment.',
    });
  }),
);

router.post(
  '/tax',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        taxObligationId: z.string().min(1),
        simulatedMethod: z.string().default('SIMULATED_CARD'),
      }),
      req.body,
    );
    const payment = await payTaxObligation({
      taxObligationId: data.taxObligationId,
      payerId: req.user.id,
      simulatedMethod: data.simulatedMethod,
      ipAddress: req.ip,
    });
    res.status(201).json({ payment });
  }),
);

router.get(
  '/admin/all',
  requireRoles('ADMIN'),
  asyncHandler(async (req, res) => {
    const payments = await listAllPayments({ paymentType: req.query.paymentType });
    res.json({ payments });
  }),
);

export default router;
