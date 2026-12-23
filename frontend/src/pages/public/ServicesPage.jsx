import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../../lib/api';
import { useAuth } from '../../context/AuthContext';
import { MODULE_LABELS } from '../../lib/status';
import { Card, EmptyState, Notice, PageHeader } from '../../components/ui';

export default function ServicesPage() {
  const { user } = useAuth();
  const [services, setServices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/api/services')
      .then((data) => setServices(data.services || []))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  const grouped = services.reduce((acc, s) => {
    acc[s.moduleCode] = acc[s.moduleCode] || [];
    acc[s.moduleCode].push(s);
    return acc;
  }, {});

  // Citizen gets a /citizen-prefixed detail path so they stay inside the portal
  const detailPath = (code) =>
    user?.role === 'CITIZEN' ? `/citizen/services/${code}` : `/services/${code}`;

  return (
    <div className="mx-auto max-w-6xl px-4 py-10">
      <PageHeader
        title="Service Catalogue"
        subtitle="Browse government services available through the Adama E-Government prototype platform."
      />
      <Notice tone="warn">
        Fees, procedures, and document requirements shown are sample values for the academic prototype only.
      </Notice>

      {loading && (
        <div className="mt-10 flex items-center justify-center gap-3 text-sm text-slate-500">
          <svg className="h-5 w-5 animate-spin text-brand-600" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z" />
          </svg>
          Loading services…
        </div>
      )}

      {!loading && error && <Notice tone="danger" className="mt-4">{error}</Notice>}

      {!loading && !error && services.length === 0 && (
        <EmptyState title="No services available" body="The service catalogue is currently empty. Please ensure the database has been seeded." />
      )}

      {!loading && !error && services.length > 0 && (
        <div className="mt-6 space-y-8">
          {Object.entries(grouped).map(([moduleCode, items]) => (
            <section key={moduleCode}>
              <h2 className="font-display text-lg font-semibold text-brand-900">
                {MODULE_LABELS[moduleCode] || moduleCode}
              </h2>
              <div className="mt-3 grid gap-4 md:grid-cols-2 lg:grid-cols-3">
                {items.map((service) => (
                  <Card key={service.id} className="flex flex-col justify-between gap-4">
                    <div>
                      <div className="flex items-start justify-between gap-2">
                        <h3 className="font-semibold text-brand-950">{service.name}</h3>
                        {service.isPriorityService && (
                          <span className="status-pill shrink-0 bg-accent-500/15 text-accent-600">Priority</span>
                        )}
                      </div>
                      <p className="mt-2 text-sm leading-relaxed text-slate-600">{service.description}</p>
                      <p className="mt-2 text-xs text-slate-500">
                        Office: {service.department?.name || '—'}
                      </p>
                    </div>
                    <Link
                      to={detailPath(service.code)}
                      className="mt-1 inline-flex items-center rounded-lg bg-brand-800 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700"
                    >
                      {user?.role === 'CITIZEN' ? 'Apply' : 'View service'}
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
