import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { Card, Field, Input, Notice, PageHeader, Select, Button } from '../../components/ui';

export default function DepartmentWorkload() {
  const { user } = useAuth();
  const [summary, setSummary] = useState(null);
  const [apps, setApps] = useState([]);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [assigning, setAssigning] = useState({ appId: '', officerId: '' });

  const load = () => {
    if (!user?.departmentId) return;
    Promise.all([
      api(`/api/applications/department/summary?departmentId=${user.departmentId}`),
      api('/api/applications/queue'),
    ]).then(([s, q]) => { setSummary(s); setApps(q.applications || []); })
      .catch((e) => setError(e.message));
  };

  useEffect(() => { load(); }, [user]);

  const assign = async () => {
    if (!assigning.appId || !assigning.officerId) return;
    try {
      await api(`/api/applications/${assigning.appId}/assign`, { method: 'POST', body: { officerId: assigning.officerId } });
      setMsg('Application reassigned.'); setAssigning({ appId: '', officerId: '' }); load();
    } catch (e) { setError(e.message); }
  };

  const officers = summary?.officerWorkload || [];

  return (
    <div className="space-y-6">
      <PageHeader title="Workload Summary" subtitle="Reassign applications between officers in your department." />
      {error && <Notice tone="danger">{error}</Notice>}
      {msg && <Notice tone="ok">{msg}</Notice>}
      {summary && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Officer Workload</h3>
          <table className="min-w-full text-sm">
            <thead><tr className="border-b border-slate-200">
              <th className="pb-2 text-left font-medium text-slate-500">Officer</th>
              <th className="pb-2 text-left font-medium text-slate-500">Open assignments</th>
            </tr></thead>
            <tbody className="divide-y divide-slate-100">
              {officers.map((o) => (
                <tr key={o.id}><td className="py-2">{o.fullName}</td><td className="py-2 font-semibold">{o.openAssignments}</td></tr>
              ))}
            </tbody>
          </table>
        </Card>
      )}
      <Card>
        <h3 className="mb-3 font-semibold text-brand-950">Reassign Application</h3>
        <div className="flex flex-wrap gap-3">
          <Field label="Application">
            <Select value={assigning.appId} onChange={(e) => setAssigning((a) => ({ ...a, appId: e.target.value }))}>
              <option value="">Select application…</option>
              {apps.map((a) => <option key={a.id} value={a.id}>{a.referenceNumber} — {a.service?.name}</option>)}
            </Select>
          </Field>
          <Field label="Assign to officer">
            <Select value={assigning.officerId} onChange={(e) => setAssigning((a) => ({ ...a, officerId: e.target.value }))}>
              <option value="">Select officer…</option>
              {officers.map((o) => <option key={o.id} value={o.id}>{o.fullName}</option>)}
            </Select>
          </Field>
          <div className="flex items-end">
            <Button onClick={assign} disabled={!assigning.appId || !assigning.officerId}>Reassign</Button>
          </div>
        </div>
      </Card>
    </div>
  );
}
