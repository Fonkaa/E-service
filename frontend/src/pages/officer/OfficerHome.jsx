import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { Card, Notice, PageHeader } from '../../components/ui';

export default function OfficerHome() {
  const { user } = useAuth();
  const [counts, setCounts] = useState(null);

  useEffect(() => {
    if (!user?.departmentId) return;
    api(`/api/applications/department/summary?departmentId=${user.departmentId}`)
      .then((d) => setCounts(d.byStatus))
      .catch(() => {});
  }, [user]);

  const statusColors = { SUBMITTED: 'bg-sky-50 border-sky-200', UNDER_REVIEW: 'bg-indigo-50 border-indigo-200', RESUBMITTED: 'bg-cyan-50 border-cyan-200' };

  return (
    <div className="space-y-6">
      <PageHeader title={`Welcome, ${user?.fullName || 'Officer'}`}
        subtitle={`Office: ${user?.department?.name || 'Not assigned'} · Module: ${user?.department?.moduleCode || '—'}`} />
      {counts && (
        <div className="grid gap-4 md:grid-cols-3">
          {counts.filter((c) => ['SUBMITTED','UNDER_REVIEW','RESUBMITTED'].includes(c.status)).map((c) => (
            <Card key={c.status} className={`border ${statusColors[c.status] || ''}`}>
              <p className="text-xs uppercase tracking-wide text-slate-500">{c.status.replace(/_/g,' ')}</p>
              <p className="mt-1 text-3xl font-semibold text-brand-950">{c.count}</p>
            </Card>
          ))}
        </div>
      )}
      <Card>
        <Link to="/officer/queue" className="font-semibold text-brand-800 hover:underline">Go to Application Queue →</Link>
      </Card>
    </div>
  );
}
