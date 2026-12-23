import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { Button, Card, Field, Input, Notice, PageHeader } from '../../components/ui';

export default function RegisterPage() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({
    fullName: '',
    email: '',
    phone: '',
    password: '',
  });
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  const onSubmit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      await register(form);
      navigate('/citizen');
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="mx-auto max-w-lg px-4 py-10">
      <PageHeader
        title="Create citizen account"
        subtitle="Officer and administrator accounts are created by a system administrator."
      />
      <Card>
        <form className="space-y-4" onSubmit={onSubmit}>
          {error ? <Notice tone="danger">{error}</Notice> : null}
          {[
            ['fullName', 'Full name', 'text'],
            ['email', 'Email', 'email'],
            ['phone', 'Phone', 'tel'],
            ['password', 'Password (min 8 characters)', 'password'],
          ].map(([key, label, type]) => (
            <Field key={key} label={label}>
              <Input
                type={type}
                value={form[key]}
                onChange={(e) => setForm({ ...form, [key]: e.target.value })}
                required={key !== 'phone'}
              />
            </Field>
          ))}
          <Button type="submit" disabled={busy} className="w-full">
            {busy ? 'Creating account...' : 'Register'}
          </Button>
        </form>
        <p className="mt-4 text-sm text-slate-600">
          Already registered? <Link to="/login" className="font-semibold text-brand-800">Sign in</Link>
        </p>
      </Card>
    </div>
  );
}
