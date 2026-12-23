import { Router } from 'express';
import { prisma } from '../lib/prisma.js';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth, requireRoles } from '../middleware/auth.js';
import { z } from 'zod';
import { parseOrThrow } from '../shared/auth/auth.validation.js';
import { writeAuditLog } from '../shared/audit/audit.service.js';

const router = Router();

const serviceSchema = z.object({
  code: z.string().min(2).max(80),
  name: z.string().min(2).max(160),
  moduleCode: z.enum(['BUSINESS', 'LAND', 'EMPLOYMENT', 'DOCUMENT']),
  departmentId: z.string().min(1),
  description: z.string().min(5),
  instructions: z.string().min(5),
  requiredDocuments: z.array(z.string()).default([]),
  sampleFee: z.number().nonnegative(),
  currency: z.string().default('ETB'),
  isEnabled: z.boolean().default(true),
  isPriorityService: z.boolean().default(false),
  formSchemaKey: z.string().min(2),
});

router.get(
  '/',
  asyncHandler(async (_req, res) => {
    const services = await prisma.service.findMany({
      where: { isEnabled: true },
      include: { department: true },
      orderBy: [{ moduleCode: 'asc' }, { name: 'asc' }],
    });
    res.json({
      services,
      notice: 'Fees and procedures shown are sample values for the academic prototype only.',
    });
  }),
);

router.get(
  '/admin/all',
  requireAuth,
  requireRoles('ADMIN'),
  asyncHandler(async (_req, res) => {
    const services = await prisma.service.findMany({
      include: { department: true },
      orderBy: { name: 'asc' },
    });
    res.json({ services });
  }),
);

router.get(
  '/:idOrCode',
  asyncHandler(async (req, res) => {
    const service = await prisma.service.findFirst({
      where: {
        OR: [{ id: req.params.idOrCode }, { code: req.params.idOrCode }],
        isEnabled: true,
      },
      include: { department: true },
    });
    if (!service) return res.status(404).json({ error: 'Service not found' });
    res.json({
      service,
      notice: 'Sample fee and required documents are illustrative prototype data.',
    });
  }),
);

router.post(
  '/',
  requireAuth,
  requireRoles('ADMIN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(serviceSchema, req.body);
    const service = await prisma.service.create({
      data: {
        ...data,
        requiredDocuments: data.requiredDocuments,
      },
    });
    await writeAuditLog({
      actorId: req.user.id,
      actionType: 'SERVICE_CREATED',
      targetType: 'Service',
      targetId: service.id,
      ipAddress: req.ip,
    });
    res.status(201).json({ service });
  }),
);

router.patch(
  '/:id',
  requireAuth,
  requireRoles('ADMIN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(serviceSchema.partial(), req.body);
    const service = await prisma.service.update({
      where: { id: req.params.id },
      data,
    });
    await writeAuditLog({
      actorId: req.user.id,
      actionType: 'SERVICE_UPDATED',
      targetType: 'Service',
      targetId: service.id,
      ipAddress: req.ip,
    });
    res.json({ service });
  }),
);

export default router;
