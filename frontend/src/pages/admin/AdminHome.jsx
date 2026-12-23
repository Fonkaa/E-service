import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { Card, Notice, PageHeader } from '../../components/ui';

export default function AdminHome() {
  const { user } = useAuth();
  const [ov, setOv] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/api/admin/overview')
      .then((d) => setOv(d))
      .catch((e) => setError(e.message));
  }, []);

  const t = ov?.totals;

  return (
    <div className="space-y-6">
      <PageHeader title={`Welcome, ${user?.fullName || 'Administrator'}`} subtitle="Manage users, services, and monitor platform activity." />
      <Notice tone="warn">{ov?.notice || 'Academic prototype — statistics based on sample data only.'}</Notice>
      {error && <Notice tone="danger">{error}</Notice>}
      <div className="grid gap-4 md:grid-cols-4">
        {[['Registered Users', t?.users],['Applications', t?.applications],['Simulated Payments', t?.paymentsCount],['Total Fees (ETB)', t ? Number(t.paymentsSum).toFixed(2) : null]].map(([label, val]) => (
          <Card key={label}>
            <p className="text-xs uppercase tracking-wide text-slate-500">{label}</p>
            <p className="mt-1 text-2xl font-semibold text-brand-950">{val ?? '…'}</p>
          </Card>
        ))}
      </div>
      {ov?.byStatus?.length > 0 && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Applications by Status</h3>
          <div className="grid gap-2 md:grid-cols-4">
            {ov.byStatus.map((s) => (
              <div key={s.status} className="rounded-lg bg-sand-50 p-3">
                <p className="text-xs uppercase text-slate-500">{s.status.replace(/_/g,' ')}</p>
                <p className="text-xl font-semibold">{s.count}</p>
              </div>
            ))}
          </div>
        </Card>
      )}
      <div className="flex flex-wrap gap-3">
        {[['Users','/admin/users'],['Departments','/admin/departments'],['Services','/admin/services'],['Payments','/admin/payments'],['Audit Log','/admin/audit']].map(([l,to]) => (
          <Link key={to} to={to} className="rounded-lg bg-brand-800 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700">{l}</Link>
        ))}
        <a href="/api/admin/reports/applications.csv" className="rounded-lg bg-sand-100 px-4 py-2 text-sm font-semibold text-brand-900 hover:bg-sand-50" download>Export CSV</a>
      </div>
    </div>
  );
}
