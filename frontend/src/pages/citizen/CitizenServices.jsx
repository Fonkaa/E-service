import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { MODULE_LABELS } from '../../lib/status';
import { Card, EmptyState, Notice, PageHeader } from '../../components/ui';

export default function CitizenServices() {
  const [services, setServices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/api/services')
      .then((d) => setServices(d.services || []))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  const grouped = services.reduce((acc, s) => {
    acc[s.moduleCode] = acc[s.moduleCode] || [];
    acc[s.moduleCode].push(s);
    return acc;
  }, {});

  return (
    <div className="space-y-6">
      <PageHeader
        title="Service Catalogue"
        subtitle="Select a service to view details and start your application."
      />
      <Notice tone="warn">
        Fees and procedures are sample values for the academic prototype only.
      </Notice>

      {loading && (
        <div className="flex items-center gap-3 py-10 text-sm text-slate-500">
          <svg className="h-5 w-5 animate-spin text-brand-600" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z" />
          </svg>
          Loading services…
        </div>
      )}

      {!loading && error && <Notice tone="danger">{error}</Notice>}

      {!loading && !error && services.length === 0 && (
        <EmptyState title="No services available" body="The service catalogue is currently empty." />
      )}

      {!loading && !error && services.length > 0 && (
        <div className="space-y-8">
          {Object.entries(grouped).map(([moduleCode, items]) => (
            <section key={moduleCode}>
              <h2 className="font-display text-lg font-semibold text-brand-900">
                {MODULE_LABELS[moduleCode] || moduleCode}
              </h2>
              <div className="mt-3 grid gap-4 md:grid-cols-2">
                {items.map((service) => (
                  <Card key={service.id} className="flex flex-col gap-3">
                    <div>
                      <div className="flex items-start justify-between gap-2">
                        <h3 className="font-semibold text-brand-950">{service.name}</h3>
                        {service.isPriorityService && (
                          <span className="status-pill shrink-0 bg-accent-500/15 text-accent-600 text-xs">Priority</span>
                        )}
                      </div>
                      <p className="mt-2 text-sm text-slate-600 leading-relaxed">{service.description}</p>
                      <p className="mt-1 text-xs text-slate-500">Office: {service.department?.name || '—'}</p>
                    </div>
                    <Link
                      to={`/citizen/services/${service.code}`}
                      className="inline-flex items-center rounded-lg bg-brand-800 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700 self-start"
                    >
                      Apply →
                    </Link>
                  </Card>
                ))}
              </div>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
