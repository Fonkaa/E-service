import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { homePathForRole } from '../../lib/status';
import { Button, Card, Field, Input, Notice, PageHeader } from '../../components/ui';

export default function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState('citizen@adama-egov.local');
  const [password, setPassword] = useState('Citizen123!');
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  const onSubmit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      const user = await login(email, password);
      navigate(homePathForRole(user.role));
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="mx-auto max-w-lg px-4 py-10">
      <PageHeader
        title="Sign in"
        subtitle="Use your prototype account. Demo credentials are prefilled for the sample citizen."
      />
      <Card>
        <form className="space-y-4" onSubmit={onSubmit}>
          {error ? <Notice tone="danger">{error}</Notice> : null}
          <Field label="Email">
            <Input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </Field>
          <Field label="Password">
            <Input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </Field>
          <Button type="submit" disabled={busy} className="w-full">
            {busy ? 'Signing in...' : 'Sign in'}
          </Button>
        </form>
        <p className="mt-4 text-sm text-slate-600">
          No account yet? <Link to="/register" className="font-semibold text-brand-800">Register</Link>
        </p>
        <Notice tone="info" className="mt-4">
          Demo: admin@adama-egov.local / Admin123! · officer.business@adama-egov.local / Officer123!
        </Notice>
      </Card>
    </div>
  );
}
