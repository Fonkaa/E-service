import { prisma } from '../../lib/prisma.js';
import { createNotification } from '../notifications/notification.service.js';
import { writeAuditLog } from '../audit/audit.service.js';

function txRef(prefix) {
  const stamp = Date.now().toString().slice(-10);
  const rand = Math.floor(Math.random() * 900 + 100);
  return `${prefix}-${stamp}-${rand}`;
}

export async function payServiceFee({
  applicationId,
  payerId,
  simulatedMethod = 'SIMULATED_CARD',
  ipAddress,
}) {
  const application = await prisma.application.findUnique({
    where: { id: applicationId },
    include: { service: true, payments: true },
  });
  if (!application || application.applicantId !== payerId) {
    const err = new Error('Application not found');
    err.status = 404;
    throw err;
  }
  if (!['SUBMITTED', 'RESUBMITTED', 'UNDER_REVIEW', 'APPROVED', 'COMPLETED'].includes(application.status)) {
    const err = new Error('Application must be submitted before payment');
    err.status = 400;
    throw err;
  }

  const existing = application.payments.find(
    (p) => p.paymentType === 'SERVICE_FEE' && p.status === 'COMPLETED',
  );
  if (existing) return existing;

  const amount = application.service.sampleFee;
  const payment = await prisma.payment.create({
    data: {
      transactionRef: txRef('PAY'),
      payerId,
      applicationId,
      amount,
      currency: application.service.currency || 'ETB',
      paymentType: 'SERVICE_FEE',
      status: 'COMPLETED',
      simulatedMethod,
      receiptNote: 'Simulated service fee payment — sample value only (not a real transaction).',
    },
  });

  await createNotification({
    recipientId: payerId,
    applicationId,
    title: 'Simulated payment recorded',
    message: `Simulated payment ${payment.transactionRef} for ${application.referenceNumber} was recorded.`,
  });

  await writeAuditLog({
    actorId: payerId,
    actionType: 'SIMULATED_SERVICE_PAYMENT',
    targetType: 'Payment',
    targetId: payment.id,
    details: { applicationId, amount: String(amount) },
    ipAddress,
  });

  return payment;
}

export async function payTaxObligation({
  taxObligationId,
  payerId,
  simulatedMethod = 'SIMULATED_CARD',
  ipAddress,
}) {
  const obligation = await prisma.taxObligation.findUnique({ where: { id: taxObligationId } });
  if (!obligation || obligation.userId !== payerId) {
    const err = new Error('Tax obligation not found');
    err.status = 404;
    throw err;
  }
  if (obligation.status === 'PAID') {
    const err = new Error('Obligation already paid (simulated)');
    err.status = 400;
    throw err;
  }

  const payment = await prisma.$transaction(async (tx) => {
    const created = await tx.payment.create({
      data: {
        transactionRef: txRef('TAX'),
        payerId,
        taxObligationId,
        amount: obligation.amountDue,
        currency: obligation.currency,
        paymentType: 'TAX',
        status: 'COMPLETED',
        simulatedMethod,
        receiptNote: 'Simulated tax payment — sample data only (not connected to any tax authority).',
      },
    });
    await tx.taxObligation.update({
      where: { id: taxObligationId },
      data: { status: 'PAID' },
    });
    return created;
  });

  await createNotification({
    recipientId: payerId,
    title: 'Simulated tax payment recorded',
    message: `Simulated tax payment ${payment.transactionRef} was recorded against your sample obligation.`,
  });

  await writeAuditLog({
    actorId: payerId,
    actionType: 'SIMULATED_TAX_PAYMENT',
    targetType: 'Payment',
    targetId: payment.id,
    details: { taxObligationId },
    ipAddress,
  });

  return payment;
}

export async function listUserPayments(userId) {
  return prisma.payment.findMany({
    where: { payerId: userId },
    include: { application: true, taxObligation: true },
    orderBy: { createdAt: 'desc' },
  });
}

export async function listAllPayments(filters = {}) {
  return prisma.payment.findMany({
    where: {
      ...(filters.paymentType ? { paymentType: filters.paymentType } : {}),
    },
    include: {
      payer: { select: { id: true, fullName: true, email: true } },
      application: true,
      taxObligation: true,
    },
    orderBy: { createdAt: 'desc' },
    take: 200,
  });
}
