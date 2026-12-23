import { prisma } from '../../lib/prisma.js';

export async function writeAuditLog({
  actorId = null,
  actionType,
  targetType = null,
  targetId = null,
  details = null,
  ipAddress = null,
}) {
  return prisma.auditLog.create({
    data: {
      actorId,
      actionType,
      targetType,
      targetId,
      details: details ?? undefined,
      ipAddress,
    },
  });
}
