import { prisma } from '../../lib/prisma.js';

export async function createNotification({
  recipientId,
  title,
  message,
  applicationId = null,
}) {
  return prisma.notification.create({
    data: {
      recipientId,
      title,
      message,
      applicationId,
    },
  });
}

export async function listNotifications(userId, { unreadOnly = false } = {}) {
  return prisma.notification.findMany({
    where: {
      recipientId: userId,
      ...(unreadOnly ? { isRead: false } : {}),
    },
    orderBy: { createdAt: 'desc' },
    take: 100,
  });
}

export async function markNotificationRead(userId, notificationId) {
  const item = await prisma.notification.findFirst({
    where: { id: notificationId, recipientId: userId },
  });
  if (!item) return null;
  return prisma.notification.update({
    where: { id: notificationId },
    data: { isRead: true },
  });
}

export async function markAllNotificationsRead(userId) {
  await prisma.notification.updateMany({
    where: { recipientId: userId, isRead: false },
    data: { isRead: true },
  });
}

export async function unreadCount(userId) {
  return prisma.notification.count({
    where: { recipientId: userId, isRead: false },
  });
}
