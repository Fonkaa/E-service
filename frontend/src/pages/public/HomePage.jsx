import { Link } from 'react-router-dom';
import { Notice } from '../../components/ui';

export default function HomePage() {
  return (
    <div>
      <section className="relative overflow-hidden bg-brand-950 text-white">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_80%_20%,rgba(18,150,109,0.25),transparent_35%),linear-gradient(120deg,rgba(26,69,104,0.4),transparent)]" />
        <div className="relative mx-auto grid max-w-6xl gap-10 px-4 py-16 md:grid-cols-[1.2fr_0.8fr] md:py-24">
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.18em] text-accent-500">
              Adama City · Academic Prototype
            </p>
            <h1 className="mt-4 font-display text-4xl font-semibold leading-tight md:text-5xl">
              Centralized E-Government Service Platform
            </h1>
            <p className="mt-5 max-w-2xl text-base text-white/80 md:text-lg">
              One secure web portal for citizens, business owners, officers, and administrators to
              request, process, and track selected city services through a shared application
              workflow.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link
                to="/services"
                className="rounded-lg bg-accent-500 px-5 py-3 text-sm font-semibold text-white hover:bg-accent-600"
              >
                Browse services
              </Link>
              <Link
                to="/register"
                className="rounded-lg border border-white/25 px-5 py-3 text-sm font-semibold text-white hover:bg-white/10"
              >
                Create account
              </Link>
            </div>
          </div>
          <div className="card-surface rounded-3xl p-6 text-brand-950">
            <h2 className="font-display text-xl font-semibold">Four service modules</h2>
            <ul className="mt-4 space-y-3 text-sm text-slate-700">
              <li>Business Registration and Licensing</li>
              <li>Land and Property Services</li>
              <li>Employment and Job Seeker Services</li>
              <li>Document and Certificate Services</li>
            </ul>
            <p className="mt-5 text-xs text-slate-500">
              First complete prototype services: New Business Registration, Land Information Request,
              Job Seeker Registration, and Certificate Request.
            </p>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-6xl space-y-6 px-4 py-12">
        <Notice tone="warn">
          This is an academic Systems Engineering prototype. Fees, procedures, and records are sample
          data. Payments and tax features are simulated and are not connected to banks or official
          government systems.
        </Notice>
        <div className="grid gap-4 md:grid-cols-3">
          {[
            {
              title: 'Citizens & business owners',
              body: 'Browse services, submit applications, upload documents, track status, and download sample issued documents.',
            },
            {
              title: 'Government officers',
              body: 'Review department queues, request corrections, approve or reject with reasons, and issue sample outputs.',
            },
            {
              title: 'Administrators',
              body: 'Manage users, departments, services, audit logs, and prototype summary reports.',
            },
          ].map((item) => (
            <div key={item.title} className="card-surface rounded-2xl p-5">
              <h3 className="font-display text-lg font-semibold text-brand-900">{item.title}</h3>
              <p className="mt-2 text-sm text-slate-600">{item.body}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
