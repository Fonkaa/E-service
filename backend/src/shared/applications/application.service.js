import { prisma } from '../../lib/prisma.js';
import { createNotification } from '../notifications/notification.service.js';
import { writeAuditLog } from '../audit/audit.service.js';
import {
  canTransition,
  CITIZEN_EDITABLE_STATUSES,
  OFFICER_QUEUE_STATUSES,
} from './workflow.js';
import { generateIssuedDocument } from '../documents/pdf.service.js';
import { onApplicationApproved } from '../../modules/moduleHooks.js';

async function nextReferenceNumber(tx) {
  const year = new Date().getFullYear();
  const prefix = `APP-${year}-`;
  const latest = await tx.application.findFirst({
    where: { referenceNumber: { startsWith: prefix } },
    orderBy: { referenceNumber: 'desc' },
    select: { referenceNumber: true },
  });
  let seq = 1;
  if (latest?.referenceNumber) {
    const part = latest.referenceNumber.split('-').pop();
    seq = Number(part) + 1;
  }
  return `${prefix}${String(seq).padStart(6, '0')}`;
}

async function recordStatusChange(tx, {
  applicationId,
  fromStatus,
  toStatus,
  actorId,
  note,
}) {
  await tx.applicationStatusHistory.create({
    data: {
      applicationId,
      fromStatus: fromStatus || null,
      toStatus,
      actorId: actorId || null,
      note: note || null,
    },
  });
}

export async function createDraftApplication({
  applicantId,
  serviceId,
  formData = {},
  ipAddress,
}) {
  const service = await prisma.service.findFirst({
    where: { id: serviceId, isEnabled: true },
  });
  if (!service) {
    const err = new Error('Service not found or disabled');
    err.status = 404;
    throw err;
  }

  return prisma.$transaction(async (tx) => {
    const referenceNumber = await nextReferenceNumber(tx);
    const application = await tx.application.create({
      data: {
        referenceNumber,
        applicantId,
        serviceId,
        formData,
        status: 'DRAFT',
      },
      include: { service: true },
    });
    await recordStatusChange(tx, {
      applicationId: application.id,
      fromStatus: null,
      toStatus: 'DRAFT',
      actorId: applicantId,
      note: 'Application draft created',
    });
    await writeAuditLog({
      actorId: applicantId,
      actionType: 'APPLICATION_DRAFT_CREATED',
      targetType: 'Application',
      targetId: application.id,
      details: { referenceNumber, serviceCode: service.code },
      ipAddress,
    });
    return application;
  });
}

export async function updateDraftApplication({
  applicationId,
  applicantId,
  formData,
}) {
  const app = await prisma.application.findUnique({ where: { id: applicationId } });
  if (!app || app.applicantId !== applicantId) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }
  if (!CITIZEN_EDITABLE_STATUSES.includes(app.status)) {
    const err = new Error('Application cannot be edited in its current status');
    err.status = 400;
    throw err;
  }
  return prisma.application.update({
    where: { id: applicationId },
    data: { formData },
    include: { service: true, documents: true },
  });
}

export async function submitApplication({ applicationId, applicantId, ipAddress }) {
  const app = await prisma.application.findUnique({
    where: { id: applicationId },
    include: { service: true },
  });
  if (!app || app.applicantId !== applicantId) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }

  const toStatus = app.status === 'CORRECTION_REQUESTED' ? 'RESUBMITTED' : 'SUBMITTED';
  if (!canTransition(app.status, toStatus)) {
    const err = new Error(`Cannot submit from status ${app.status}`);
    err.status = 400;
    throw err;
  }

  const updated = await prisma.$transaction(async (tx) => {
    const result = await tx.application.update({
      where: { id: applicationId },
      data: {
        status: toStatus,
        submittedAt: app.submittedAt || new Date(),
        correctionNote: toStatus === 'RESUBMITTED' ? null : app.correctionNote,
      },
      include: { service: true },
    });
    await recordStatusChange(tx, {
      applicationId,
      fromStatus: app.status,
      toStatus,
      actorId: applicantId,
      note: toStatus === 'RESUBMITTED' ? 'Application resubmitted' : 'Application submitted',
    });
    return result;
  });

  await createNotification({
    recipientId: applicantId,
    applicationId,
    title: toStatus === 'RESUBMITTED' ? 'Application resubmitted' : 'Application submitted',
    message: `Your application ${app.referenceNumber} is now ${toStatus.replaceAll('_', ' ').toLowerCase()}.`,
  });

  await writeAuditLog({
    actorId: applicantId,
    actionType: 'APPLICATION_SUBMITTED',
    targetType: 'Application',
    targetId: applicationId,
    details: { toStatus, referenceNumber: app.referenceNumber },
    ipAddress,
  });

  return updated;
}

export async function transitionApplication({
  applicationId,
  actor,
  toStatus,
  note,
  ipAddress,
}) {
  const app = await prisma.application.findUnique({
    where: { id: applicationId },
    include: {
      service: { include: { department: true } },
      applicant: true,
      payments: true,
    },
  });
  if (!app) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }

  if (!canTransition(app.status, toStatus)) {
    const err = new Error(`Invalid transition from ${app.status} to ${toStatus}`);
    err.status = 400;
    throw err;
  }

  if (['OFFICER', 'DEPARTMENT_HEAD'].includes(actor.role)) {
    if (actor.departmentId && app.service.departmentId !== actor.departmentId) {
      const err = new Error('Application is not in your department');
      err.status = 403;
      throw err;
    }
  }

  if (toStatus === 'CORRECTION_REQUESTED' && !note) {
    const err = new Error('Correction reason is required');
    err.status = 400;
    throw err;
  }
  if (toStatus === 'REJECTED' && !note) {
    const err = new Error('Rejection reason is required');
    err.status = 400;
    throw err;
  }

  // Warn-only safeguard (approved design, Scenario A1): approval is permitted
  // even when the simulated service fee has not been recorded, but the warning
  // is preserved in the status history and the applicant notification.
  const feeRequired = Number(app.service?.sampleFee ?? 0) > 0;
  const hasPaidFee = (app.payments || []).some(
    (p) => p.paymentType === 'SERVICE_FEE' && p.status === 'COMPLETED',
  );
  const unpaidFeeWarning =
    toStatus === 'APPROVED' && feeRequired && !hasPaidFee
      ? ' Approved without a recorded simulated service fee payment.'
      : '';
  const effectiveNote = unpaidFeeWarning
    ? `${note || ''}${unpaidFeeWarning}`.trim()
    : note;

  const updated = await prisma.$transaction(async (tx) => {
    const data = {
      status: toStatus,
      assignedOfficerId: actor.role === 'OFFICER' || actor.role === 'DEPARTMENT_HEAD'
        ? actor.id
        : app.assignedOfficerId,
    };
    if (toStatus === 'CORRECTION_REQUESTED') data.correctionNote = note;
    if (toStatus === 'REJECTED') data.rejectionReason = note;
    if (toStatus === 'COMPLETED') data.completedAt = new Date();

    const result = await tx.application.update({
      where: { id: applicationId },
      data,
      include: { service: true, applicant: true },
    });

    await recordStatusChange(tx, {
      applicationId,
      fromStatus: app.status,
      toStatus,
      actorId: actor.id,
      note: effectiveNote,
    });

    return result;
  });

  const statusLabel = toStatus.replaceAll('_', ' ').toLowerCase();
  await createNotification({
    recipientId: app.applicantId,
    applicationId,
    title: `Application ${statusLabel}`,
    message: note
      ? `Application ${app.referenceNumber}: ${statusLabel}. Note: ${note}${unpaidFeeWarning}`
      : `Application ${app.referenceNumber} is now ${statusLabel}.${unpaidFeeWarning}`,
  });

  if (toStatus === 'APPROVED') {
    await onApplicationApproved({ application: updated, actor });
    await transitionApplication({
      applicationId,
      actor,
      toStatus: 'COMPLETED',
      note: 'Output generated and application completed',
      ipAddress,
    });
    return prisma.application.findUnique({
      where: { id: applicationId },
      include: {
        service: true,
        documents: true,
        payments: true,
        statusHistory: { orderBy: { createdAt: 'asc' } },
        issuedDocument: true,
        businessRecord: true,
        jobSeekerProfile: true,
      },
    });
  }

  await writeAuditLog({
    actorId: actor.id,
    actionType: 'APPLICATION_STATUS_CHANGED',
    targetType: 'Application',
    targetId: applicationId,
    details: { from: app.status, to: toStatus, note },
    ipAddress,
  });

  return updated;
}

export async function assignApplication({
  applicationId,
  departmentHead,
  officerId,
  ipAddress,
}) {
  if (departmentHead.role !== 'DEPARTMENT_HEAD' && departmentHead.role !== 'ADMIN') {
    const err = new Error('Only department heads or admins can assign applications');
    err.status = 403;
    throw err;
  }

  const officer = await prisma.user.findUnique({ where: { id: officerId } });
  if (!officer || !['OFFICER', 'DEPARTMENT_HEAD'].includes(officer.role)) {
    const err = new Error('Target user is not an officer');
    err.status = 400;
    throw err;
  }

  const app = await prisma.application.findUnique({
    where: { id: applicationId },
    include: { service: true },
  });
  if (!app) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }

  if (
    departmentHead.role === 'DEPARTMENT_HEAD' &&
    departmentHead.departmentId !== app.service.departmentId
  ) {
    const err = new Error('Application is outside your department');
    err.status = 403;
    throw err;
  }

  const updated = await prisma.application.update({
    where: { id: applicationId },
    data: { assignedOfficerId: officerId },
    include: { assignedOfficer: true, service: true },
  });

  await createNotification({
    recipientId: officerId,
    applicationId,
    title: 'Application assigned',
    message: `Application ${app.referenceNumber} was assigned to you.`,
  });

  await writeAuditLog({
    actorId: departmentHead.id,
    actionType: 'APPLICATION_ASSIGNED',
    targetType: 'Application',
    targetId: applicationId,
    details: { officerId },
    ipAddress,
  });

  return updated;
}

export async function getApplicationForUser(applicationId, user) {
  const app = await prisma.application.findUnique({
    where: { id: applicationId },
    include: {
      service: { include: { department: true } },
      documents: true,
      payments: true,
      statusHistory: {
        orderBy: { createdAt: 'asc' },
        include: { actor: { select: { id: true, fullName: true, role: true } } },
      },
      issuedDocument: true,
      businessRecord: true,
      jobSeekerProfile: true,
      applicant: { select: { id: true, fullName: true, email: true, phone: true } },
      assignedOfficer: { select: { id: true, fullName: true, email: true } },
    },
  });

  if (!app) return null;

  if (user.role === 'CITIZEN' && app.applicantId !== user.id) return null;
  if (
    ['OFFICER', 'DEPARTMENT_HEAD'].includes(user.role) &&
    user.departmentId &&
    app.service.departmentId !== user.departmentId
  ) {
    return null;
  }

  return app;
}

export async function listCitizenApplications(userId) {
  return prisma.application.findMany({
    where: { applicantId: userId },
    include: { service: true, payments: true, issuedDocument: true },
    orderBy: { updatedAt: 'desc' },
  });
}

export async function listOfficerQueue({ departmentId, status, serviceId }) {
  return prisma.application.findMany({
    where: {
      service: { departmentId },
      status: status ? status : { in: OFFICER_QUEUE_STATUSES },
      ...(serviceId ? { serviceId } : {}),
    },
    include: {
      service: true,
      applicant: { select: { id: true, fullName: true, email: true } },
      assignedOfficer: { select: { id: true, fullName: true } },
      payments: true,
    },
    orderBy: { submittedAt: 'asc' },
  });
}

// Re-export for modules that generate PDFs on approval
export { generateIssuedDocument };
