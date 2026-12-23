import { useEffect, useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { api } from '../../lib/api';
import { StatusBadge } from '../../components/StatusBadge';
import { EmptyState, Notice, PageHeader, Select } from '../../components/ui';

const BASE = (role) => role === 'DEPARTMENT_HEAD' ? '/department' : '/officer';

export default function OfficerQueue({ role = 'OFFICER' }) {
  const loc = useLocation();
  const basePath = loc.pathname.startsWith('/department') ? '/department' : '/officer';
  const [apps, setApps] = useState([]);
  const [statusFilter, setStatusFilter] = useState('');
  const [error, setError] = useState('');

  const load = () => {
    const qs = statusFilter ? `?status=${statusFilter}` : '';
    api(`/api/applications/queue${qs}`)
      .then((d) => setApps(d.applications || []))
      .catch((e) => setError(e.message));
  };

  useEffect(() => { load(); }, [statusFilter]);

  return (
    <div className="space-y-6">
      <PageHeader title="Application Queue" subtitle="Applications requiring review in your office.">
      </PageHeader>
      <div className="flex gap-3">
        <Select value={statusFilter} onChange={(e) => setStatusFilter(e.target.value)} className="w-48">
          <option value="">All open statuses</option>
          <option value="SUBMITTED">Submitted</option>
          <option value="UNDER_REVIEW">Under Review</option>
          <option value="RESUBMITTED">Resubmitted</option>
        </Select>
      </div>
      {error && <Notice tone="danger">{error}</Notice>}
      {apps.length === 0 && !error && <EmptyState title="Queue is empty" body="No applications match the current filter." />}
      {apps.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="min-w-full text-sm">
            <thead className="border-b border-slate-200 bg-sand-50">
              <tr>
                {['Reference','Service','Applicant','Status','Submitted','Assigned',''].map((h) => (
                  <th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {apps.map((app) => (
                <tr key={app.id} className="hover:bg-sand-50">
                  <td className="whitespace-nowrap px-4 py-3 font-mono text-xs text-brand-800">{app.referenceNumber}</td>
                  <td className="px-4 py-3 font-medium">{app.service?.name}</td>
                  <td className="px-4 py-3">{app.applicant?.fullName}</td>
                  <td className="px-4 py-3"><StatusBadge status={app.status} /></td>
                  <td className="whitespace-nowrap px-4 py-3 text-slate-600">{app.submittedAt ? new Date(app.submittedAt).toLocaleDateString() : '—'}</td>
                  <td className="px-4 py-3 text-slate-600">{app.assignedOfficer?.fullName || '—'}</td>
                  <td className="px-4 py-3">
                    <Link to={`${basePath}/applications/${app.id}`} className="font-semibold text-brand-800 hover:underline">Review →</Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
