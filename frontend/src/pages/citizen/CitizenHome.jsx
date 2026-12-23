import { Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { Card, Notice, PageHeader } from '../../components/ui';

export default function CitizenHome() {
  const { user } = useAuth();
  return (
    <div className="space-y-6">
      <PageHeader
        title={`Welcome, ${user?.fullName || 'Citizen'}`}
        subtitle="Request government services, track your applications, and manage your account."
      />
      <Notice tone="warn">
        Academic prototype — sample data and simulated payments only. Not an official government system.
      </Notice>
      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <h3 className="font-semibold text-brand-950">Start a new application</h3>
          <p className="mt-2 text-sm text-slate-600">Browse the service catalogue to find the service you need.</p>
          <Link to="/citizen/services" className="mt-4 inline-flex text-sm font-semibold text-brand-800 hover:underline">Service catalogue →</Link>
        </Card>
        <Card>
          <h3 className="font-semibold text-brand-950">My Applications</h3>
          <p className="mt-2 text-sm text-slate-600">View and track all your submitted and pending applications.</p>
          <Link to="/citizen/applications" className="mt-4 inline-flex text-sm font-semibold text-brand-800 hover:underline">View applications →</Link>
        </Card>
        <Card>
          <h3 className="font-semibold text-brand-950">Tax Obligations</h3>
          <p className="mt-2 text-sm text-slate-600">View sample tax obligations and make simulated payments.</p>
          <Link to="/citizen/tax" className="mt-4 inline-flex text-sm font-semibold text-brand-800 hover:underline">View tax obligations →</Link>
        </Card>
      </div>
    </div>
  );
}
