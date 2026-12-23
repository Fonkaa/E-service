import { Router } from 'express';
import { z } from 'zod';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth, requireRoles } from '../middleware/auth.js';
import { parseOrThrow } from '../shared/auth/auth.validation.js';
import {
  assignApplication,
  createDraftApplication,
  getApplicationForUser,
  listCitizenApplications,
  listOfficerQueue,
  submitApplication,
  transitionApplication,
  updateDraftApplication,
} from '../shared/applications/application.service.js';
import {
  attachDocument,
  getDocumentForAccess,
  replaceDocument,
  uploadMiddleware,
} from '../shared/documents/upload.service.js';
import fs from 'fs';
import { prisma } from '../lib/prisma.js';

const router = Router();

router.use(requireAuth);

router.get(
  '/mine',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const applications = await listCitizenApplications(req.user.id);
    res.json({ applications });
  }),
);

router.get(
  '/queue',
  requireRoles('OFFICER', 'DEPARTMENT_HEAD'),
  asyncHandler(async (req, res) => {
    if (!req.user.departmentId) {
      return res.status(400).json({ error: 'Officer is not assigned to a department' });
    }
    const applications = await listOfficerQueue({
      departmentId: req.user.departmentId,
      status: req.query.status,
      serviceId: req.query.serviceId,
    });
    res.json({ applications });
  }),
);

router.get(
  '/department/summary',
  requireRoles('DEPARTMENT_HEAD', 'ADMIN'),
  asyncHandler(async (req, res) => {
    const departmentId =
      req.user.role === 'ADMIN' ? req.query.departmentId : req.user.departmentId;
    if (!departmentId) return res.status(400).json({ error: 'departmentId required' });

    const grouped = await prisma.application.groupBy({
      by: ['status'],
      where: { service: { departmentId } },
      _count: { _all: true },
    });

    const officers = await prisma.user.findMany({
      where: {
        departmentId,
        role: { in: ['OFFICER', 'DEPARTMENT_HEAD'] },
      },
      select: {
        id: true,
        fullName: true,
        role: true,
        assignedApplications: {
          where: { status: { in: ['SUBMITTED', 'UNDER_REVIEW', 'RESUBMITTED'] } },
          select: { id: true },
        },
      },
    });

    res.json({
      byStatus: grouped.map((g) => ({ status: g.status, count: g._count._all })),
      officerWorkload: officers.map((o) => ({
        id: o.id,
        fullName: o.fullName,
        role: o.role,
        openAssignments: o.assignedApplications.length,
      })),
    });
  }),
);

router.get(
  '/:id',
  asyncHandler(async (req, res) => {
    const application = await getApplicationForUser(req.params.id, req.user);
    if (!application) return res.status(404).json({ error: 'Application not found' });
    res.json({ application });
  }),
);

router.post(
  '/',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        serviceId: z.string().min(1),
        formData: z.record(z.string(), z.any()).default({}),
      }),
      req.body,
    );
    const application = await createDraftApplication({
      applicantId: req.user.id,
      serviceId: data.serviceId,
      formData: data.formData,
      ipAddress: req.ip,
    });
    res.status(201).json({ application });
  }),
);

router.patch(
  '/:id',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({ formData: z.record(z.string(), z.any()) }),
      req.body,
    );
    const application = await updateDraftApplication({
      applicationId: req.params.id,
      applicantId: req.user.id,
      formData: data.formData,
    });
    res.json({ application });
  }),
);

router.post(
  '/:id/submit',
  requireRoles('CITIZEN'),
  asyncHandler(async (req, res) => {
    const application = await submitApplication({
      applicationId: req.params.id,
      applicantId: req.user.id,
      ipAddress: req.ip,
    });
    res.json({ application });
  }),
);

router.post(
  '/:id/documents',
  requireRoles('CITIZEN'),
  uploadMiddleware.single('file'),
  asyncHandler(async (req, res) => {
    if (!req.file) return res.status(400).json({ error: 'File is required' });
    const document = await attachDocument({
      applicationId: req.params.id,
      uploaderId: req.user.id,
      documentLabel: req.body.documentLabel || 'Supporting document',
      file: req.file,
    });
    res.status(201).json({ document });
  }),
);

router.put(
  '/documents/:documentId',
  requireRoles('CITIZEN'),
  uploadMiddleware.single('file'),
  asyncHandler(async (req, res) => {
    if (!req.file) return res.status(400).json({ error: 'File is required' });
    const document = await replaceDocument({
      documentId: req.params.documentId,
      uploaderId: req.user.id,
      documentLabel: req.body.documentLabel,
      file: req.file,
    });
    res.json({ document });
  }),
);

router.get(
  '/documents/:documentId/file',
  asyncHandler(async (req, res) => {
    const document = await getDocumentForAccess(req.params.documentId, req.user);
    if (!document || !fs.existsSync(document.storagePath)) {
      return res.status(404).json({ error: 'Document file not found' });
    }
    res.setHeader('Content-Type', document.mimeType);
    res.setHeader(
      'Content-Disposition',
      `inline; filename="${document.originalFilename}"`,
    );
    fs.createReadStream(document.storagePath).pipe(res);
  }),
);

router.post(
  '/:id/review',
  requireRoles('OFFICER', 'DEPARTMENT_HEAD'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(
      z.object({
        action: z.enum([
          'START_REVIEW',
          'REQUEST_CORRECTION',
          'APPROVE',
          'REJECT',
        ]),
        note: z.string().optional(),
      }),
      req.body,
    );

    const map = {
      START_REVIEW: 'UNDER_REVIEW',
      REQUEST_CORRECTION: 'CORRECTION_REQUESTED',
      APPROVE: 'APPROVED',
      REJECT: 'REJECTED',
    };

    const application = await transitionApplication({
      applicationId: req.params.id,
      actor: req.user,
      toStatus: map[data.action],
      note: data.note,
      ipAddress: req.ip,
    });
    res.json({ application });
  }),
);

router.post(
  '/:id/assign',
  requireRoles('DEPARTMENT_HEAD', 'ADMIN'),
  asyncHandler(async (req, res) => {
    const data = parseOrThrow(z.object({ officerId: z.string().min(1) }), req.body);
    const application = await assignApplication({
      applicationId: req.params.id,
      departmentHead: req.user,
      officerId: data.officerId,
      ipAddress: req.ip,
    });
    res.json({ application });
  }),
);

router.get(
  '/:id/issued-document/download',
  asyncHandler(async (req, res) => {
    const application = await getApplicationForUser(req.params.id, req.user);
    if (!application?.issuedDocument) {
      return res.status(404).json({ error: 'Issued document not found' });
    }
    const filePath = application.issuedDocument.pdfPath;
    if (!fs.existsSync(filePath)) {
      return res.status(404).json({ error: 'PDF file missing' });
    }
    res.download(filePath, `${application.referenceNumber}.pdf`);
  }),
);

export default router;
