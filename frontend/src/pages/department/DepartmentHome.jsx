import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { Card, Notice, PageHeader } from '../../components/ui';

export default function DepartmentHome() {
  const { user } = useAuth();
  const [summary, setSummary] = useState(null);

  useEffect(() => {
    if (!user?.departmentId) return;
    api(`/api/applications/department/summary?departmentId=${user.departmentId}`)
      .then((d) => setSummary(d))
      .catch(() => {});
  }, [user]);

  const statusColors = { SUBMITTED:'bg-sky-50', UNDER_REVIEW:'bg-indigo-50', RESUBMITTED:'bg-cyan-50', APPROVED:'bg-emerald-50', COMPLETED:'bg-teal-50', REJECTED:'bg-rose-50' };

  return (
    <div className="space-y-6">
      <PageHeader title={`Welcome, ${user?.fullName || 'Department Head'}`}
        subtitle={`Office: ${user?.department?.name || 'Not assigned'} · Module: ${user?.department?.moduleCode || '—'}`} />
      <Notice tone="warn">Academic prototype — sample data only.</Notice>
      {summary && (
        <>
          <div className="grid gap-4 md:grid-cols-4">
            {summary.byStatus?.map((s) => (
              <Card key={s.status} className={statusColors[s.status] || ''}>
                <p className="text-xs uppercase tracking-wide text-slate-500">{s.status.replace(/_/g,' ')}</p>
                <p className="mt-1 text-3xl font-semibold text-brand-950">{s.count}</p>
              </Card>
            ))}
          </div>
          <Card>
            <h3 className="mb-3 font-semibold text-brand-950">Officer Workload</h3>
            <table className="min-w-full text-sm">
              <thead><tr className="border-b border-slate-200">
                <th className="pb-2 text-left font-medium text-slate-500">Officer</th>
                <th className="pb-2 text-left font-medium text-slate-500">Role</th>
                <th className="pb-2 text-left font-medium text-slate-500">Open assignments</th>
              </tr></thead>
              <tbody className="divide-y divide-slate-100">
                {summary.officerWorkload?.map((o) => (
                  <tr key={o.id}><td className="py-2">{o.fullName}</td><td className="py-2 text-xs text-slate-500">{o.role.replace('_',' ')}</td><td className="py-2 font-semibold">{o.openAssignments}</td></tr>
                ))}
              </tbody>
            </table>
          </Card>
        </>
      )}
      <div className="flex gap-3">
        <Link to="/department/queue" className="rounded-lg bg-brand-800 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700">Application Queue</Link>
        <Link to="/department/workload" className="rounded-lg bg-sand-100 px-4 py-2 text-sm font-semibold text-brand-900 hover:bg-sand-50">Workload Summary</Link>
      </div>
    </div>
  );
}
