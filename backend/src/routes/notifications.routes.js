import { Router } from 'express';
import { asyncHandler } from '../middleware/errorHandler.js';
import { requireAuth } from '../middleware/auth.js';
import {
  listNotifications,
  markAllNotificationsRead,
  markNotificationRead,
  unreadCount,
} from '../shared/notifications/notification.service.js';

const router = Router();

router.use(requireAuth);

router.get(
  '/',
  asyncHandler(async (req, res) => {
    const notifications = await listNotifications(req.user.id, {
      unreadOnly: req.query.unreadOnly === 'true',
    });
    const unread = await unreadCount(req.user.id);
    res.json({ notifications, unread });
  }),
);

router.post(
  '/:id/read',
  asyncHandler(async (req, res) => {
    const notification = await markNotificationRead(req.user.id, req.params.id);
    if (!notification) return res.status(404).json({ error: 'Notification not found' });
    res.json({ notification });
  }),
);

router.post(
  '/read-all',
  asyncHandler(async (req, res) => {
    await markAllNotificationsRead(req.user.id);
    res.json({ ok: true });
  }),
);

export default router;
