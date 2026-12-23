import fs from 'fs';
import path from 'path';
import multer from 'multer';
import { prisma } from '../../lib/prisma.js';
import { env } from '../../config/env.js';
import { CITIZEN_EDITABLE_STATUSES } from '../applications/workflow.js';

function ensureUploadDir() {
  if (!fs.existsSync(env.uploadDir)) fs.mkdirSync(env.uploadDir, { recursive: true });
}

const storage = multer.diskStorage({
  destination: (_req, _file, cb) => {
    ensureUploadDir();
    cb(null, env.uploadDir);
  },
  filename: (_req, file, cb) => {
    const safe = file.originalname.replace(/[^a-zA-Z0-9._-]/g, '_');
    cb(null, `${Date.now()}_${safe}`);
  },
});

const ALLOWED = new Set(['application/pdf', 'image/jpeg', 'image/jpg', 'image/png']);

export const uploadMiddleware = multer({
  storage,
  limits: { fileSize: 5 * 1024 * 1024 },
  fileFilter: (_req, file, cb) => {
    if (!ALLOWED.has(file.mimetype)) {
      return cb(new Error('Only PDF, JPEG, JPG, and PNG files are allowed'));
    }
    cb(null, true);
  },
});

export async function attachDocument({
  applicationId,
  uploaderId,
  documentLabel,
  file,
}) {
  const app = await prisma.application.findUnique({ where: { id: applicationId } });
  if (!app || app.applicantId !== uploaderId) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }
  if (!CITIZEN_EDITABLE_STATUSES.includes(app.status)) {
    const err = new Error('Documents can only be uploaded for draft or correction-requested applications');
    err.status = 400;
    throw err;
  }

  return prisma.applicationDocument.create({
    data: {
      applicationId,
      uploaderId,
      documentLabel: documentLabel || 'Supporting document',
      originalFilename: file.originalname,
      storedFilename: file.filename,
      mimeType: file.mimetype,
      fileSize: file.size,
      storagePath: path.join(env.uploadDir, file.filename),
    },
  });
}

export async function replaceDocument({
  documentId,
  uploaderId,
  file,
  documentLabel,
}) {
  const existing = await prisma.applicationDocument.findUnique({
    where: { id: documentId },
    include: { application: true },
  });
  if (!existing || existing.uploaderId !== uploaderId) {
    const err = new Error('Document not found');
    err.status = 404;
    throw err;
  }
  if (!CITIZEN_EDITABLE_STATUSES.includes(existing.application.status)) {
    const err = new Error('Document cannot be replaced in the current application status');
    err.status = 400;
    throw err;
  }

  if (fs.existsSync(existing.storagePath)) {
    fs.unlinkSync(existing.storagePath);
  }

  return prisma.applicationDocument.update({
    where: { id: documentId },
    data: {
      documentLabel: documentLabel || existing.documentLabel,
      originalFilename: file.originalname,
      storedFilename: file.filename,
      mimeType: file.mimetype,
      fileSize: file.size,
      storagePath: path.join(env.uploadDir, file.filename),
    },
  });
}

export async function getDocumentForAccess(documentId, user) {
  const doc = await prisma.applicationDocument.findUnique({
    where: { id: documentId },
    include: {
      application: { include: { service: true } },
    },
  });
  if (!doc) return null;

  if (user.role === 'CITIZEN' && doc.application.applicantId !== user.id) return null;
  if (
    ['OFFICER', 'DEPARTMENT_HEAD'].includes(user.role) &&
    user.departmentId &&
    doc.application.service.departmentId !== user.departmentId
  ) {
    return null;
  }
  return doc;
}
