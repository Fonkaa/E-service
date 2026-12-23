import { Card, Notice } from '../../components/ui';

export default function AboutPage() {
  return (
    <div className="mx-auto max-w-4xl space-y-6 px-4 py-10">
      <h1 className="font-display text-3xl font-semibold text-brand-950">About the platform</h1>
      <Notice>
        Design of a Centralized E-Government Service Platform for Adama City, Ethiopia — Introduction
        to Systems Engineering course project prototype.
      </Notice>
      <Card className="space-y-3 text-sm text-slate-700">
        <p>
          The platform demonstrates how four government service areas can share one modular monolith
          architecture with common authentication, application management, document handling,
          notifications, simulated payments, and audit logging.
        </p>
        <p>
          External banking and government-database integrations are intentionally simulated. Official
          fees, office names, and legal procedures remain subject to verification and are shown only
          as sample values in this prototype.
        </p>
      </Card>
    </div>
  );
}
