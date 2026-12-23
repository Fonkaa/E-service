export function PageHeader({ title, subtitle, action, children }) {
  return (
    <div className="mb-6 flex flex-wrap items-end justify-between gap-3">
      <div>
        <h2 className="font-display text-2xl font-semibold text-brand-950">{title}</h2>
        {subtitle ? <p className="mt-1 max-w-3xl text-sm text-slate-600">{subtitle}</p> : null}
      </div>
      {action || children}
    </div>
  );
}

export function Notice({ children, tone = 'info' }) {
  const tones = {
    info: 'border-sky-200 bg-sky-50 text-sky-950',
    warn: 'border-amber-200 bg-amber-50 text-amber-950',
    ok: 'border-emerald-200 bg-emerald-50 text-emerald-950',
    danger: 'border-rose-200 bg-rose-50 text-rose-950',
  };
  return (
    <div className={`rounded-xl border px-4 py-3 text-sm ${tones[tone]}`}>{children}</div>
  );
}

export function Card({ children, className = '' }) {
  return <div className={`card-surface rounded-2xl p-5 ${className}`}>{children}</div>;
}

export function Button({ children, variant = 'primary', className = '', ...props }) {
  const variants = {
    primary: 'bg-brand-800 text-white hover:bg-brand-700',
    secondary: 'bg-sand-100 text-brand-900 hover:bg-sand-50',
    accent: 'bg-accent-600 text-white hover:bg-accent-500',
    danger: 'bg-danger-600 text-white hover:bg-rose-700',
  };
  return (
    <button
      type="button"
      className={`inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-semibold transition disabled:cursor-not-allowed disabled:opacity-50 ${variants[variant]} ${className}`}
      {...props}
    >
      {children}
    </button>
  );
}

export function Field({ label, children, hint }) {
  return (
    <label className="block space-y-1.5 text-sm">
      <span className="font-medium text-brand-900">{label}</span>
      {children}
      {hint ? <span className="block text-xs text-slate-500">{hint}</span> : null}
    </label>
  );
}

export function Input(props) {
  return (
    <input
      {...props}
      className={`w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm outline-none ring-brand-500 focus:ring-2 ${props.className || ''}`}
    />
  );
}

export function Select(props) {
  return (
    <select
      {...props}
      className={`w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm outline-none ring-brand-500 focus:ring-2 ${props.className || ''}`}
    />
  );
}

export function TextArea(props) {
  return (
    <textarea
      {...props}
      className={`w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm outline-none ring-brand-500 focus:ring-2 ${props.className || ''}`}
    />
  );
}

export function EmptyState({ title, body }) {
  return (
    <Card className="text-center">
      <h3 className="font-display text-lg font-semibold text-brand-900">{title}</h3>
      <p className="mt-2 text-sm text-slate-600">{body}</p>
    </Card>
  );
}
