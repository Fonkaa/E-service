import { STATUS_LABELS, STATUS_STYLES } from '../lib/status';

export function StatusBadge({ status }) {
  return (
    <span className={`status-pill ${STATUS_STYLES[status] || 'bg-slate-100 text-slate-700'}`}>
      {STATUS_LABELS[status] || status}
    </span>
  );
}
