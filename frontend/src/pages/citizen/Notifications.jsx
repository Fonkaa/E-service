import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Button, Card, Notice, PageHeader } from '../../components/ui';

export default function Notifications() {
  const [notifications, setNotifications] = useState([]);
  const [unread, setUnread] = useState(0);
  const [error, setError] = useState('');

  const load = () =>
    api('/api/notifications')
      .then((d) => { setNotifications(d.notifications || []); setUnread(d.unread || 0); })
      .catch((e) => setError(e.message));

  useEffect(() => { load(); }, []);

  const markAllRead = async () => {
    await api('/api/notifications/read-all', { method: 'POST' });
    load();
  };

  const markRead = async (id) => {
    await api(`/api/notifications/${id}/read`, { method: 'POST' });
    load();
  };

  return (
    <div className="space-y-6">
      <PageHeader
        title={`Notifications${unread ? ` (${unread} unread)` : ''}`}
        subtitle="Application status changes, payment confirmations, and system messages."
        action={unread > 0 ? <Button variant="secondary" onClick={markAllRead}>Mark all as read</Button> : null}
      />
      {error && <Notice tone="danger">{error}</Notice>}
      {notifications.length === 0 && !error && <p className="text-sm text-slate-600">No notifications yet.</p>}
      <div className="space-y-3">
        {notifications.map((n) => (
          <Card key={n.id} className={`flex items-start justify-between gap-4 ${!n.isRead ? 'border-l-4 border-brand-600' : ''}`}>
            <div>
              <p className={`font-semibold ${!n.isRead ? 'text-brand-950' : 'text-slate-700'}`}>{n.title}</p>
              <p className="mt-1 text-sm text-slate-600">{n.message}</p>
              <p className="mt-1 text-xs text-slate-400">{new Date(n.createdAt).toLocaleString()}</p>
            </div>
            {!n.isRead && (
              <Button variant="secondary" className="shrink-0 text-xs" onClick={() => markRead(n.id)}>Mark read</Button>
            )}
          </Card>
        ))}
      </div>
    </div>
  );
}
