import { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { Button, Card, Notice, PageHeader } from '../../components/ui';

export default function ServiceDetailPage() {
  const { code } = useParams();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [service, setService] = useState(null);
  const [notice, setNotice] = useState('');
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api(`/api/services/${code}`)
      .then((data) => {
        setService(data.service);
        setNotice(data.notice || '');
      })
      .catch((err) => setError(err.message));
  }, [code]);

  const startApplication = async () => {
    if (!user) {
      navigate('/login');
      return;
    }
    setBusy(true);
    try {
      const data = await api('/api/applications', {
        method: 'POST',
        body: { serviceId: service.id, formData: {} },
      });
      navigate(`/citizen/applications/${data.application.id}`);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  if (error && !service) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-10">
        <Notice tone="danger">{error}</Notice>
      </div>
    );
  }

  if (!service) {
    return <div className="px-4 py-10 text-center text-sm text-slate-600">Loading service...</div>;
  }

  const docs = Array.isArray(service.requiredDocuments) ? service.requiredDocuments : [];

  return (
    <div className="mx-auto max-w-3xl space-y-4 px-4 py-10">
      <PageHeader title={service.name} subtitle={service.description} />
      {notice ? <Notice tone="warn">{notice}</Notice> : null}
      {error ? <Notice tone="danger">{error}</Notice> : null}
      <Card className="space-y-4 text-sm text-slate-700">
        <div>
          <h3 className="font-semibold text-brand-900">Instructions</h3>
          <p className="mt-1">{service.instructions}</p>
        </div>
        <div>
          <h3 className="font-semibold text-brand-900">Required documents (sample)</h3>
          <ul className="mt-1 list-disc space-y-1 pl-5">
            {docs.map((doc) => (
              <li key={doc}>{doc}</li>
            ))}
          </ul>
        </div>
        <p>
          Sample fee:{' '}
          <strong>
            {Number(service.sampleFee).toFixed(2)} {service.currency}
          </strong>{' '}
          (illustrative prototype value)
        </p>
        <p>Responsible office: {service.department?.name}</p>
        <div className="flex flex-wrap gap-3 pt-2">
          <Button onClick={startApplication} disabled={busy || (user && user.role !== 'CITIZEN')}>
            {busy ? 'Starting...' : 'Start application'}
          </Button>
          <Link to="/services" className="rounded-lg bg-sand-100 px-4 py-2 text-sm font-semibold">
            Back to catalogue
          </Link>
        </div>
        {user && user.role !== 'CITIZEN' ? (
          <Notice tone="info">Only citizen accounts can start service applications.</Notice>
        ) : null}
      </Card>
    </div>
  );
}
