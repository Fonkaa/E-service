import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { StatusBadge } from '../../components/StatusBadge';
import { EmptyState, Notice, PageHeader } from '../../components/ui';

export default function MyApplications() {
  const [apps, setApps] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/api/applications/mine')
      .then((d) => setApps(d.applications || []))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="space-y-6">
      <PageHeader
        title="My Applications"
        subtitle="All service applications you have started or submitted."
        action={
          <Link to="/services" className="rounded-lg bg-brand-800 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700">
            Start new application
          </Link>
        }
      />
      {error && <Notice tone="danger">{error}</Notice>}
      {loading && <p className="text-sm text-slate-600">Loading…</p>}
      {!loading && !error && apps.length === 0 && (
        <EmptyState
          title="No applications yet"
          body="Start an application from the service catalogue to see it here."
        />
      )}
      {apps.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="min-w-full text-sm">
            <thead className="border-b border-slate-200 bg-sand-50">
              <tr>
                {['Reference', 'Service', 'Status', 'Submitted', 'Updated', ''].map((h) => (
                  <th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {apps.map((app) => (
                <tr key={app.id} className="hover:bg-sand-50">
                  <td className="whitespace-nowrap px-4 py-3 font-mono text-xs text-brand-800">{app.referenceNumber}</td>
                  <td className="px-4 py-3 font-medium text-brand-950">{app.service?.name}</td>
                  <td className="px-4 py-3"><StatusBadge status={app.status} /></td>
                  <td className="whitespace-nowrap px-4 py-3 text-slate-600">{app.submittedAt ? new Date(app.submittedAt).toLocaleDateString() : '—'}</td>
                  <td className="whitespace-nowrap px-4 py-3 text-slate-600">{new Date(app.updatedAt).toLocaleDateString()}</td>
                  <td className="px-4 py-3">
                    <Link to={`/citizen/applications/${app.id}`} className="font-semibold text-brand-800 hover:underline">View →</Link>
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
