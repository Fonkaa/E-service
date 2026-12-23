import { Router } from 'express';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth, requireRoles } from '../middleware/auth.js';
import { parseOrThrow } from '../shared/auth/auth.validation.js';
import { createUserByAdmin, sanitizeUser } from '../shared/auth/auth.service.js';
import { writeAuditLog } from '../shared/audit/audit.service.js';

const router = Router();

router.use(requireAuth, requireRoles('ADMIN'));

router.get(
  '/overview',
  asyncHandler(async (_req, res) => {
    const [
      users,
      applications,
      payments,
      byStatus,
      byModule,
    ] = await Promise.all([
      prisma.user.count(),
      prisma.application.count(),
      prisma.payment.aggregate({ _sum: { amount: true }, _count: true }),
      prisma.application.groupBy({ by: ['status'], _count: { _all: true } }),
      prisma.application.groupBy({
        by: ['serviceId'],
        _count: { _all: true },
      }),
    ]);

    const services = await prisma.service.findMany({ select: { id: true, name: true, moduleCode: true } });
    const serviceMap = Object.fromEntries(services.map((s) => [s.id, s]));

    res.json({
      totals: {
        users,
        applications,
        paymentsCount: payments._count,
        paymentsSum: payments._sum.amount || 0,
      },
      byStatus: byStatus.map((s) => ({ status: s.status, count: s._count._all })),
      byService: byModule.map((s) => ({
        serviceId: s.serviceId,
        serviceName: serviceMap[s.serviceId]?.name,
        moduleCode: serviceMap[s.serviceId]?.moduleCode,
        count: s._count._all,
      })),
      notice: 'Prototype statistics based on sample data only.',
    });
  }),
);

router.get(
  '/users',
  asyncHandler(async (_req, res) => {
    const users = await prisma.user.findMany({
      include: { department: true },
      orderBy: { createdAt: 'desc' },
    });
    res.json({ users: users.map(sanitizeUser) });
  }),
);

router.post(
  '/users',
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        fullName: z.string().min(2),
        email: z.string().email(),
        password: z.string().min(8),
        phone: z.string().optional(),
        role: z.enum(['CITIZEN', 'OFFICER', 'DEPARTMENT_HEAD', 'ADMIN']),
        departmentId: z.string().optional().nullable(),
        accountStatus: z.enum(['ACTIVE', 'DISABLED', 'LOCKED']).optional(),
      }),
      req.body,
    );
    const user = await createUserByAdmin(data, req.user.id, req.ip);
    res.status(201).json({ user });
  }),
);

router.patch(
  '/users/:id',
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        fullName: z.string().min(2).optional(),
        phone: z.string().optional().nullable(),
        role: z.enum(['CITIZEN', 'OFFICER', 'DEPARTMENT_HEAD', 'ADMIN']).optional(),
        departmentId: z.string().optional().nullable(),
        accountStatus: z.enum(['ACTIVE', 'DISABLED', 'LOCKED']).optional(),
      }),
      req.body,
    );
    const user = await prisma.user.update({
      where: { id: req.params.id },
      data,
      include: { department: true },
    });
    await writeAuditLog({
      actorId: req.user.id,
      actionType: 'ADMIN_USER_UPDATED',
      targetType: 'User',
      targetId: user.id,
      details: data,
      ipAddress: req.ip,
    });
    res.json({ user: sanitizeUser(user) });
  }),
);

router.get(
  '/departments',
  asyncHandler(async (_req, res) => {
    const departments = await prisma.department.findMany({
      include: { _count: { select: { users: true, services: true } } },
      orderBy: { name: 'asc' },
    });
    res.json({ departments });
  }),
);

router.post(
  '/departments',
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        name: z.string().min(2),
        code: z.string().min(2),
        moduleCode: z.enum(['BUSINESS', 'LAND', 'EMPLOYMENT', 'DOCUMENT']),
        description: z.string().optional(),
      }),
      req.body,
    );
    const department = await prisma.department.create({ data });
    res.status(201).json({ department });
  }),
);

router.patch(
  '/departments/:id',
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        name: z.string().min(2).optional(),
        description: z.string().optional(),
      }),
      req.body,
    );
    const department = await prisma.department.update({
      where: { id: req.params.id },
      data,
    });
    res.json({ department });
  }),
);

router.get(
  '/audit-logs',
  asyncHandler(async (req, res) => {
    const logs = await prisma.auditLog.findMany({
      where: {
        ...(req.query.actionType ? { actionType: String(req.query.actionType) } : {}),
      },
      include: { actor: { select: { id: true, fullName: true, email: true, role: true } } },
      orderBy: { createdAt: 'desc' },
      take: 200,
    });
    res.json({ logs });
  }),
);

router.get(
  '/reports/applications.csv',
  asyncHandler(async (_req, res) => {
    const apps = await prisma.application.findMany({
      include: {
        service: true,
        applicant: true,
      },
      orderBy: { createdAt: 'desc' },
      take: 1000,
    });
    const header = 'reference,service,module,applicant,status,submittedAt,createdAt';
    const rows = apps.map((a) =>
      [
        a.referenceNumber,
        JSON.stringify(a.service.name),
        a.service.moduleCode,
        JSON.stringify(a.applicant.fullName),
        a.status,
        a.submittedAt?.toISOString() || '',
        a.createdAt.toISOString(),
      ].join(','),
    );
    res.setHeader('Content-Type', 'text/csv');
    res.setHeader('Content-Disposition', 'attachment; filename="applications.csv"');
    res.send([header, ...rows].join('\n'));
  }),
);

export default router;
