import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Button, Card, Notice, PageHeader } from '../../components/ui';

export default function TaxObligations() {
  const [obligations, setObligations] = useState([]);
  const [notice, setNotice] = useState('');
  const [error, setError] = useState('');
  const [paying, setPaying] = useState(null);
  const [msg, setMsg] = useState('');

  const load = () =>
    api('/api/payments/tax-obligations')
      .then((d) => { setObligations(d.obligations || []); setNotice(d.notice || ''); })
      .catch((e) => setError(e.message));

  useEffect(() => { load(); }, []);

  const pay = async (id) => {
    setPaying(id); setMsg('');
    try {
      await api('/api/payments/tax', { method: 'POST', body: { taxObligationId: id } });
      setMsg('Simulated tax payment recorded.');
      load();
    } catch (e) {
      setMsg(e.message);
    } finally {
      setPaying(null);
    }
  };

  return (
    <div className="space-y-6">
      <PageHeader title="Tax Obligations" subtitle="Sample tax obligations for demonstration. Not connected to any official tax authority." />
      {notice && <Notice tone="warn">{notice}</Notice>}
      {error && <Notice tone="danger">{error}</Notice>}
      {msg && <Notice tone="ok">{msg}</Notice>}
      {obligations.length === 0 && !error && <p className="text-sm text-slate-600">No sample tax obligations found.</p>}
      <div className="space-y-4">
        {obligations.map((o) => (
          <Card key={o.id} className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <p className="font-semibold text-brand-950">{o.obligationType}</p>
              <p className="text-sm text-slate-600">{o.description}</p>
              <p className="mt-1 text-sm">
                Amount: <strong>{Number(o.amountDue).toFixed(2)} {o.currency}</strong> · Due: {new Date(o.dueDate).toLocaleDateString()}
              </p>
            </div>
            <div>
              {o.status === 'UNPAID' ? (
                <Button variant="accent" onClick={() => pay(o.id)} disabled={paying === o.id}>
                  {paying === o.id ? 'Processing…' : 'Pay (simulated)'}
                </Button>
              ) : (
                <span className="status-pill bg-teal-100 text-teal-900">Paid (simulated)</span>
              )}
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
