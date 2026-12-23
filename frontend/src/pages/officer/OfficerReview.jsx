import { useCallback, useEffect, useState } from 'react';
import { useLocation, useParams } from 'react-router-dom';
import { api } from '../../lib/api';
import { StatusBadge } from '../../components/StatusBadge';
import { Button, Card, Field, Notice, PageHeader, TextArea } from '../../components/ui';

export default function OfficerReview() {
  const { id } = useParams();
  const loc = useLocation();
  const basePath = loc.pathname.startsWith('/department') ? '/department' : '/officer';
  const [app, setApp] = useState(null);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState('');
  const [reason, setReason] = useState('');
  const [showReason, setShowReason] = useState('');

  const load = useCallback(() =>
    api(`/api/applications/${id}`)
      .then((d) => setApp(d.application))
      .catch((e) => setError(e.message)),
  [id]);

  useEffect(() => { load(); }, [load]);

  const transition = async (action, note) => {
    setBusy(action); setMsg(''); setError('');
    try {
      await api(`/api/applications/${id}/review`, { method: 'POST', body: { action, note } });
      setMsg(`Action: ${action.replace(/_/g,' ')} recorded.`);
      setShowReason(''); setReason('');
      load();
    } catch (e) { setError(e.message); }
    finally { setBusy(''); }
  };

  if (!app) return <p className="p-6 text-sm text-slate-600">{error || 'Loading…'}</p>;

  const isReviewable = app.status === 'UNDER_REVIEW';
  const canStartReview = ['SUBMITTED', 'RESUBMITTED'].includes(app.status);
  const form = app.formData || {};

  return (
    <div className="space-y-6">
      <PageHeader
        title={app.service?.name || 'Application Review'}
        subtitle={`Reference: ${app.referenceNumber} · Applicant: ${app.applicant?.fullName}`}
        action={<StatusBadge status={app.status} />}
      />
      {error && <Notice tone="danger">{error}</Notice>}
      {msg && <Notice tone="ok">{msg}</Notice>}

      {/* Officer action panel */}
      <Card>
        <h3 className="mb-3 font-semibold text-brand-950">Officer Actions</h3>
        {app.status === 'COMPLETED' || app.status === 'REJECTED' ? (
          <p className="text-sm text-slate-600">This application is closed.</p>
        ) : (
          <div className="flex flex-wrap gap-3">
            {canStartReview && (
              <Button disabled={!!busy} onClick={() => transition('START_REVIEW')}>
                {busy === 'START_REVIEW' ? 'Setting…' : 'Start review'}
              </Button>
            )}
            {isReviewable && (
              <>
                <Button variant="accent" disabled={!!busy} onClick={() => transition('APPROVE')}>
                  {busy === 'APPROVE' ? 'Approving…' : 'Approve'}
                </Button>
                <Button variant="secondary" disabled={!!busy} onClick={() => setShowReason(showReason === 'REQUEST_CORRECTION' ? '' : 'REQUEST_CORRECTION')}>
                  Request correction
                </Button>
                <Button variant="danger" disabled={!!busy} onClick={() => setShowReason(showReason === 'REJECT' ? '' : 'REJECT')}>
                  Reject
                </Button>
              </>
            )}
          </div>
        )}
        {showReason && (
          <div className="mt-4 space-y-3">
            <Field label={showReason === 'REJECT' ? 'Rejection reason (required)' : 'Correction reason (required)'}>
              <TextArea value={reason} onChange={(e) => setReason(e.target.value)} rows={3} />
            </Field>
            <div className="flex gap-2">
              <Button disabled={!reason.trim() || !!busy}
                variant={showReason === 'REJECT' ? 'danger' : 'secondary'}
                onClick={() => transition(showReason, reason)}>
                {busy === showReason ? 'Submitting…' : 'Confirm'}
              </Button>
              <Button variant="secondary" onClick={() => { setShowReason(''); setReason(''); }}>Cancel</Button>
            </div>
          </div>
        )}
      </Card>

      {/* Form data */}
      <Card>
        <h3 className="mb-3 font-semibold text-brand-950">Application Data</h3>
        <dl className="grid gap-2 text-sm md:grid-cols-2">
          {Object.entries(form).filter(([, v]) => v).map(([k, v]) => (
            <div key={k}>
              <dt className="font-medium text-slate-500 capitalize">{k.replace(/([A-Z])/g, ' $1')}</dt>
              <dd className="text-brand-950">{String(v)}</dd>
            </div>
          ))}
        </dl>
      </Card>

      {/* Documents */}
      {app.documents?.length > 0 && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Uploaded Documents ({app.documents.length})</h3>
          <ul className="space-y-2">
            {app.documents.map((doc) => (
              <li key={doc.id} className="flex items-center justify-between text-sm">
                <span>{doc.documentLabel} — {doc.originalFilename}</span>
                <a href={`/api/applications/documents/${doc.id}/file`} target="_blank" rel="noreferrer"
                  className="font-semibold text-brand-800 hover:underline">View</a>
              </li>
            ))}
          </ul>
        </Card>
      )}

      {/* Payment status */}
      {app.payments?.length > 0 && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Payment Status</h3>
          {app.payments.map((p) => (
            <p key={p.id} className="text-sm">
              <strong>{p.paymentType.replace('_', ' ')}</strong> · {p.transactionRef} ·
              {Number(p.amount).toFixed(2)} {p.currency} ·
              <span className="ml-1 text-teal-700">{p.status}</span>
            </p>
          ))}
        </Card>
      )}

      {/* Issued document */}
      {app.issuedDocument && (
        <Card>
          <h3 className="mb-2 font-semibold text-brand-950">Issued Document</h3>
          <p className="text-sm">{app.issuedDocument.documentType} · Ref: {app.issuedDocument.referenceNumber}</p>
          <a href={`/api/applications/${id}/issued-document/download`}
            className="mt-2 inline-flex rounded-lg bg-accent-600 px-4 py-2 text-sm font-semibold text-white hover:bg-accent-500">
            Download PDF
          </a>
        </Card>
      )}

      {/* Status history */}
      <Card>
        <h3 className="mb-3 font-semibold text-brand-950">Status History</h3>
        <ul className="space-y-2">
          {app.statusHistory?.map((h) => (
            <li key={h.id} className="flex flex-wrap items-start gap-2 text-sm">
              <span className="font-mono text-xs text-slate-400">{new Date(h.createdAt).toLocaleString()}</span>
              <StatusBadge status={h.toStatus} />
              {h.note && <span className="italic text-slate-600">— {h.note}</span>}
              {h.actor && <span className="text-xs text-slate-400">by {h.actor.fullName}</span>}
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
