import { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { api } from '../../lib/api';
import { Button, Card, Notice, PageHeader } from '../../components/ui';

export default function CitizenServiceDetail() {
  const { code } = useParams();
  const navigate = useNavigate();
  const [service, setService] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api(`/api/services/${code}`)
      .then((d) => setService(d.service))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, [code]);

  const startApplication = async () => {
    setBusy(true);
    setError('');
    try {
      const data = await api('/api/applications', {
        method: 'POST',
        body: { serviceId: service.id, formData: {} },
      });
      navigate(`/citizen/applications/${data.application.id}`);
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center gap-3 py-16 text-sm text-slate-500">
        <svg className="h-5 w-5 animate-spin text-brand-600" fill="none" viewBox="0 0 24 24">
          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z" />
        </svg>
        Loading service details…
      </div>
    );
  }

  if (!service) {
    return <Notice tone="danger">{error || 'Service not found.'}</Notice>;
  }

  const docs = Array.isArray(service.requiredDocuments) ? service.requiredDocuments : [];
  const hasFee = Number(service.sampleFee) > 0;

  return (
    <div className="space-y-6">
      <PageHeader
        title={service.name}
        subtitle={service.description}
      />
      {error && <Notice tone="danger">{error}</Notice>}

      <Card className="space-y-5 text-sm text-slate-700">
        {/* Instructions */}
        <div>
          <h3 className="font-semibold text-brand-900">How to apply</h3>
          <p className="mt-1">{service.instructions}</p>
        </div>

        {/* Required documents */}
        {docs.length > 0 && (
          <div>
            <h3 className="font-semibold text-brand-900">Required documents (sample)</h3>
            <ul className="mt-1 list-disc space-y-1 pl-5 text-slate-600">
              {docs.map((doc) => <li key={doc}>{doc}</li>)}
            </ul>
          </div>
        )}

        {/* Responsible office */}
        <div>
          <h3 className="font-semibold text-brand-900">Responsible office</h3>
          <p className="mt-1 text-slate-600">{service.department?.name || '—'}</p>
        </div>

        {/* Fee — shown here, NOT on catalogue cards */}
        {hasFee && (
          <div className="rounded-lg border border-amber-200 bg-amber-50 px-4 py-3">
            <p className="text-xs font-semibold uppercase tracking-wide text-amber-800">Sample service fee</p>
            <p className="mt-1 text-lg font-semibold text-amber-900">
              {Number(service.sampleFee).toFixed(2)} {service.currency}
            </p>
            <p className="mt-1 text-xs text-amber-700">
              Illustrative prototype value only. You will confirm and complete the simulated payment after submission.
            </p>
          </div>
        )}
        {!hasFee && (
          <p className="text-sm text-slate-600">No sample fee is required for this service.</p>
        )}

        {/* Actions */}
        <div className="flex flex-wrap gap-3 pt-1">
          <Button onClick={startApplication} disabled={busy}>
            {busy ? 'Starting application…' : 'Start application'}
          </Button>
          <Link to="/citizen/services" className="rounded-lg bg-sand-100 px-4 py-2 text-sm font-semibold text-brand-900 hover:bg-sand-50">
            ← Back to catalogue
          </Link>
        </div>
      </Card>
    </div>
  );
}
