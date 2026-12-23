import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Notice, PageHeader, Select } from '../../components/ui';

export default function AdminPayments() {
  const [payments, setPayments] = useState([]);
  const [filter, setFilter] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    const qs = filter ? `?paymentType=${filter}` : '';
    api(`/api/payments/admin/all${qs}`)
      .then((d) => setPayments(d.payments || []))
      .catch((e) => setError(e.message));
  }, [filter]);

  return (
    <div className="space-y-6">
      <PageHeader title="Payment Overview" subtitle="All simulated service fee and tax payments. Sample data only — not real transactions." />
      {error && <Notice tone="danger">{error}</Notice>}
      <div className="flex gap-3">
        <Select value={filter} onChange={(e) => setFilter(e.target.value)} className="w-48">
          <option value="">All types</option>
          <option value="SERVICE_FEE">Service Fee</option>
          <option value="TAX">Tax</option>
        </Select>
      </div>
      {payments.length === 0 && !error && <p className="text-sm text-slate-600">No payment records yet.</p>}
      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="border-b bg-sand-50">
            <tr>{['Transaction Ref','Payer','Type','Amount (ETB)','Status','Date'].map((h) => <th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase text-slate-500">{h}</th>)}</tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {payments.map((p) => (
              <tr key={p.id} className="hover:bg-sand-50">
                <td className="whitespace-nowrap px-4 py-2 font-mono text-xs text-brand-800">{p.transactionRef}</td>
                <td className="px-4 py-2">{p.payer?.fullName || '—'}</td>
                <td className="px-4 py-2 text-xs text-slate-500">{p.paymentType.replace('_',' ')}</td>
                <td className="px-4 py-2 font-semibold">{Number(p.amount).toFixed(2)}</td>
                <td className="px-4 py-2"><span className="status-pill bg-teal-100 text-teal-800">{p.status}</span></td>
                <td className="whitespace-nowrap px-4 py-2 text-slate-600">{new Date(p.createdAt).toLocaleDateString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
