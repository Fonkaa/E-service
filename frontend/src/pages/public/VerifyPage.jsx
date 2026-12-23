import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { api } from '../../lib/api';
import { Button, Card, Field, Input, Notice, PageHeader } from '../../components/ui';

export default function VerifyPage() {
  const { referenceNumber: routeRef } = useParams();
  const [referenceNumber, setReferenceNumber] = useState(routeRef || '');
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  const verify = async (ref = referenceNumber) => {
    if (!ref) return;
    setBusy(true);
    setError('');
    setResult(null);
    try {
      const data = await api(`/api/verify/${encodeURIComponent(ref)}`);
      setResult(data);
    } catch (err) {
      setError(err.message || 'Document not found');
    } finally {
      setBusy(false);
    }
  };

  useEffect(() => {
    if (routeRef) verify(routeRef);
  }, [routeRef]);

  return (
    <div className="mx-auto max-w-xl space-y-4 px-4 py-10">
      <PageHeader
        title="Verify issued document"
        subtitle="Enter a prototype document reference number. No login required."
      />
      <Card>
        <form
          className="space-y-4"
          onSubmit={(e) => {
            e.preventDefault();
            verify();
          }}
        >
          <Field label="Reference number">
            <Input
              value={referenceNumber}
              onChange={(e) => setReferenceNumber(e.target.value)}
              placeholder="APP-2026-000001"
              required
            />
          </Field>
          <Button type="submit" disabled={busy}>
            {busy ? 'Checking...' : 'Verify'}
          </Button>
        </form>
      </Card>
      {error ? <Notice tone="danger">{error}</Notice> : null}
      {result ? (
        <Notice tone="ok">
          <p className="font-semibold">Document found (prototype verification)</p>
          <p className="mt-1">Type: {result.documentType}</p>
          <p>Holder: {result.holderName}</p>
          <p>Service: {result.serviceName}</p>
          <p>Issued: {new Date(result.issueDate).toLocaleDateString()}</p>
          <p className="mt-2 text-xs">{result.note}</p>
        </Notice>
      ) : null}
    </div>
  );
}
