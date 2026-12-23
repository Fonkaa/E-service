import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Notice, PageHeader, Select } from '../../components/ui';

const ACTION_TYPES = ['','USER_REGISTERED','USER_LOGIN','APPLICATION_DRAFT_CREATED','APPLICATION_SUBMITTED','APPLICATION_STATUS_CHANGED','APPLICATION_ASSIGNED','SIMULATED_SERVICE_PAYMENT','SIMULATED_TAX_PAYMENT','SERVICE_CREATED','SERVICE_UPDATED','ADMIN_USER_CREATED','ADMIN_USER_UPDATED'];

export default function AdminAuditLog() {
  const [logs, setLogs] = useState([]);
  const [filter, setFilter] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    const qs = filter ? `?actionType=${filter}` : '';
    api(`/api/admin/audit-logs${qs}`)
      .then((d) => setLogs(d.logs || []))
      .catch((e) => setError(e.message));
  }, [filter]);

  return (
    <div className="space-y-6">
      <PageHeader title="Audit Log" subtitle="Append-only record of significant platform events (prototype sample data)." />
      {error && <Notice tone="danger">{error}</Notice>}
      <div className="flex gap-3">
        <Select value={filter} onChange={(e) => setFilter(e.target.value)} className="w-64">
          <option value="">All action types</option>
          {ACTION_TYPES.filter(Boolean).map((a) => <option key={a} value={a}>{a.replace(/_/g,' ')}</option>)}
        </Select>
      </div>
      {logs.length === 0 && !error && <p className="text-sm text-slate-600">No audit log entries yet.</p>}
      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="border-b bg-sand-50">
            <tr>{['Timestamp','Actor','Action','Target'].map((h) => <th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase text-slate-500">{h}</th>)}</tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {logs.map((l) => (
              <tr key={l.id} className="hover:bg-sand-50">
                <td className="whitespace-nowrap px-4 py-2 font-mono text-xs text-slate-500">{new Date(l.createdAt).toLocaleString()}</td>
                <td className="px-4 py-2 text-slate-700">{l.actor?.fullName || l.actor?.email || '—'}</td>
                <td className="px-4 py-2"><span className="status-pill bg-slate-100 text-slate-700">{l.actionType.replace(/_/g,' ')}</span></td>
                <td className="px-4 py-2 text-slate-600">{l.targetType ? `${l.targetType} ${l.targetId?.slice(0,8)}…` : '—'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
