export const STATUS_LABELS = {
  DRAFT: 'Draft',
  SUBMITTED: 'Submitted',
  UNDER_REVIEW: 'Under Review',
  CORRECTION_REQUESTED: 'Correction Requested',
  RESUBMITTED: 'Resubmitted',
  APPROVED: 'Approved',
  REJECTED: 'Rejected',
  COMPLETED: 'Completed',
};

export const STATUS_STYLES = {
  DRAFT: 'bg-slate-100 text-slate-700',
  SUBMITTED: 'bg-sky-100 text-sky-800',
  UNDER_REVIEW: 'bg-indigo-100 text-indigo-800',
  CORRECTION_REQUESTED: 'bg-amber-100 text-amber-900',
  RESUBMITTED: 'bg-cyan-100 text-cyan-900',
  APPROVED: 'bg-emerald-100 text-emerald-800',
  REJECTED: 'bg-rose-100 text-rose-800',
  COMPLETED: 'bg-teal-100 text-teal-900',
};

export const MODULE_LABELS = {
  BUSINESS: 'Business Registration and Licensing',
  LAND: 'Land and Property Services',
  EMPLOYMENT: 'Employment and Job Seeker Services',
  DOCUMENT: 'Document and Certificate Services',
};

export function homePathForRole(role) {
  switch (role) {
    case 'ADMIN':
      return '/admin';
    case 'OFFICER':
      return '/officer';
    case 'DEPARTMENT_HEAD':
      return '/department';
    default:
      return '/citizen';
  }
}
