import { useCallback, useEffect, useRef, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { api } from '../../lib/api';
import { fieldsForService } from '../../lib/forms';
import { StatusBadge } from '../../components/StatusBadge';
import { Button, Card, Field, Input, Notice, PageHeader, Select, TextArea } from '../../components/ui';

export default function ApplicationWorkspace() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [app, setApp] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);
  const [formData, setFormData] = useState({});
  const fileRef = useRef(null);
  const [fileLabel, setFileLabel] = useState('Supporting document');
  const [payBusy, setPayBusy] = useState(false);

  const load = useCallback(() =>
    api(`/api/applications/${id}`)
      .then((d) => {
        setApp(d.application);
        setFormData(d.application.formData || {});
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  , [id]);

  useEffect(() => { load(); }, [load]);

  const isEditable = app && ['DRAFT', 'CORRECTION_REQUESTED'].includes(app.status);
  const canSubmit = isEditable;
  const canPay = app && ['SUBMITTED', 'RESUBMITTED', 'UNDER_REVIEW', 'APPROVED', 'COMPLETED'].includes(app.status)
    && Number(app.service?.sampleFee) > 0
    && !app.payments?.find((p) => p.paymentType === 'SERVICE_FEE' && p.status === 'COMPLETED');

  const updateForm = async () => {
    setBusy(true); setMsg('');
    try {
      await api(`/api/applications/${id}`, { method: 'PATCH', body: { formData } });
      setMsg('Form saved.');
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  };

  const submit = async () => {
    setBusy(true); setMsg('');
    try {
      await api(`/api/applications/${id}`, { method: 'PATCH', body: { formData } });
      await api(`/api/applications/${id}/submit`, { method: 'POST' });
      setMsg('Application submitted.');
      load();
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  };

  const uploadDoc = async () => {
    if (!fileRef.current?.files?.[0]) return;
    setBusy(true); setMsg('');
    const form = new FormData();
    form.append('file', fileRef.current.files[0]);
    form.append('documentLabel', fileLabel);
    try {
      await api(`/api/applications/${id}/documents`, { method: 'POST', body: form });
      setMsg('Document uploaded.');
      fileRef.current.value = '';
      load();
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  };

  const pay = async () => {
    setPayBusy(true); setMsg('');
    try {
      await api('/api/payments/service-fee', { method: 'POST', body: { applicationId: id } });
      setMsg('Simulated payment recorded.');
      load();
    } catch (e) { setError(e.message); }
    finally { setPayBusy(false); }
  };

  if (loading) return <p className="p-6 text-sm text-slate-600">Loading application…</p>;
  if (!app) return <Notice tone="danger">Application not found.</Notice>;

  const fields = fieldsForService(app.service?.formSchemaKey || '');
  const servicePaid = app.payments?.find((p) => p.paymentType === 'SERVICE_FEE' && p.status === 'COMPLETED');

  return (
    <div className="space-y-6">
      <PageHeader
        title={app.service?.name || 'Application'}
        subtitle={`Reference: ${app.referenceNumber}`}
        action={<StatusBadge status={app.status} />}
      />
      {error && <Notice tone="danger">{error}</Notice>}
      {msg && <Notice tone="ok">{msg}</Notice>}
      {app.correctionNote && (
        <Notice tone="warn">
          <strong>Correction requested by officer:</strong> {app.correctionNote}
        </Notice>
      )}
      {app.rejectionReason && (
        <Notice tone="danger">
          <strong>Application rejected:</strong> {app.rejectionReason}
        </Notice>
      )}

      {/* Application form */}
      <Card>
        <h3 className="mb-4 font-semibold text-brand-950">Application Form</h3>
        {!isEditable && <Notice tone="info">Form is read-only in the current status.</Notice>}
        <div className="mt-3 grid gap-4 md:grid-cols-2">
          {fields.map(([key, label, type]) =>
            type === 'textarea' ? (
              <div key={key} className="md:col-span-2">
                <Field label={label}>
                  <TextArea
                    value={formData[key] || ''}
                    onChange={(e) => setFormData((f) => ({ ...f, [key]: e.target.value }))}
                    rows={3}
                    disabled={!isEditable}
                  />
                </Field>
              </div>
            ) : (
              <Field key={key} label={label}>
                <Input
                  type={type || 'text'}
                  value={formData[key] || ''}
                  onChange={(e) => setFormData((f) => ({ ...f, [key]: e.target.value }))}
                  disabled={!isEditable}
                />
              </Field>
            )
          )}
        </div>
        {isEditable && (
          <div className="mt-4 flex flex-wrap gap-3">
            <Button onClick={updateForm} disabled={busy} variant="secondary">Save draft</Button>
            <Button onClick={submit} disabled={busy}>Submit application</Button>
          </div>
        )}
      </Card>

      {/* Document upload */}
      {isEditable && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Upload Supporting Document</h3>
          <p className="mb-3 text-sm text-slate-600">Accepted: PDF, JPEG, JPG, PNG · Max 5 MB</p>
          <div className="flex flex-wrap gap-3">
            <Field label="Document label" className="flex-1">
              <Input value={fileLabel} onChange={(e) => setFileLabel(e.target.value)} />
            </Field>
            <Field label="File">
              <input ref={fileRef} type="file" accept=".pdf,.jpg,.jpeg,.png"
                className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm" />
            </Field>
          </div>
          <Button className="mt-3" onClick={uploadDoc} disabled={busy}>Upload document</Button>
        </Card>
      )}

      {/* Uploaded documents */}
      {app.documents?.length > 0 && (
        <Card>
          <h3 className="mb-3 font-semibold text-brand-950">Attached Documents ({app.documents.length})</h3>
          <ul className="space-y-2">
            {app.documents.map((doc) => (
              <li key={doc.id} className="flex items-center justify-between text-sm">
                <span>{doc.documentLabel} — {doc.originalFilename}</span>
                <a
                  href={`/api/applications/documents/${doc.id}/file`}
                  target="_blank" rel="noreferrer"
                  className="font-semibold text-brand-800 hover:underline"
                >
                  View
                </a>
              </li>
            ))}
          </ul>
        </Card>
      )}

      {/* Simulated payment */}
      {canPay && (
        <Card>
          <h3 className="mb-2 font-semibold text-brand-950">Simulated Service Payment</h3>
          <p className="text-sm text-slate-600">
            Sample fee: <strong>{Number(app.service?.sampleFee).toFixed(2)} {app.service?.currency}</strong> (sample value only)
          </p>
          <Button className="mt-3" variant="accent" onClick={pay} disabled={payBusy}>
            {payBusy ? 'Processing…' : 'Pay (simulated)'}
          </Button>
        </Card>
      )}
      {servicePaid && (
        <Notice tone="ok">
          Simulated payment recorded — Ref: {servicePaid.transactionRef}
        </Notice>
      )}

      {/* Issued document download */}
      {app.issuedDocument && (
        <Card>
          <h3 className="mb-2 font-semibold text-brand-950">Issued Document</h3>
          <p className="text-sm text-slate-600">Type: {app.issuedDocument.documentType} · Ref: {app.issuedDocument.referenceNumber}</p>
          <a
            href={`/api/applications/${id}/issued-document/download`}
            className="mt-3 inline-flex rounded-lg bg-accent-600 px-4 py-2 text-sm font-semibold text-white hover:bg-accent-500"
          >
            Download PDF
          </a>
        </Card>
      )}

      {/* Status history */}
      <Card>
        <h3 className="mb-3 font-semibold text-brand-950">Status History</h3>
        {app.statusHistory?.length === 0 && <p className="text-sm text-slate-600">No history yet.</p>}
        <ul className="space-y-2">
          {app.statusHistory?.map((h) => (
            <li key={h.id} className="flex flex-wrap items-start gap-2 text-sm">
              <span className="font-mono text-xs text-slate-400">{new Date(h.createdAt).toLocaleString()}</span>
              <StatusBadge status={h.toStatus} />
              {h.note && <span className="text-slate-600 italic">— {h.note}</span>}
              {h.actor && <span className="text-xs text-slate-400">by {h.actor.fullName}</span>}
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
