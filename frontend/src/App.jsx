import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';

import { AppShell, PublicShell } from './components/Layout';
import { ProtectedRoute } from './components/ProtectedRoute';

// Public pages
import HomePage from './pages/public/HomePage';
import AboutPage from './pages/public/AboutPage';
import ServicesPage from './pages/public/ServicesPage';
import ServiceDetailPage from './pages/public/ServiceDetailPage';
import LoginPage from './pages/public/LoginPage';
import RegisterPage from './pages/public/RegisterPage';
import VerifyPage from './pages/public/VerifyPage';

// Citizen pages
import CitizenHome from './pages/citizen/CitizenHome';
import CitizenServices from './pages/citizen/CitizenServices';
import CitizenServiceDetail from './pages/citizen/CitizenServiceDetail';
import MyApplications from './pages/citizen/MyApplications';
import ApplicationWorkspace from './pages/citizen/ApplicationWorkspace';
import TaxObligations from './pages/citizen/TaxObligations';
import Notifications from './pages/citizen/Notifications';

// Officer pages
import OfficerHome from './pages/officer/OfficerHome';
import OfficerQueue from './pages/officer/OfficerQueue';
import OfficerReview from './pages/officer/OfficerReview';

// Department Head pages
import DepartmentHome from './pages/department/DepartmentHome';
import DepartmentQueue from './pages/department/DepartmentQueue';
import DepartmentWorkload from './pages/department/DepartmentWorkload';

// Admin pages
import AdminHome from './pages/admin/AdminHome';
import AdminUsers from './pages/admin/AdminUsers';
import AdminDepartments from './pages/admin/AdminDepartments';
import AdminServices from './pages/admin/AdminServices';
import AdminAuditLog from './pages/admin/AdminAuditLog';
import AdminPayments from './pages/admin/AdminPayments';

const citizenNav = [
  { to: '/citizen', label: 'Dashboard' },
  { to: '/citizen/services', label: 'Service Catalogue' },
  { to: '/citizen/applications', label: 'My Applications' },
  { to: '/citizen/tax', label: 'Tax Obligations' },
  { to: '/citizen/notifications', label: 'Notifications' },
];

const officerNav = [
  { to: '/officer', label: 'Dashboard' },
  { to: '/officer/queue', label: 'Application Queue' },
];

const departmentNav = [
  { to: '/department', label: 'Dashboard' },
  { to: '/department/queue', label: 'Application Queue' },
  { to: '/department/workload', label: 'Workload Summary' },
];

const adminNav = [
  { to: '/admin', label: 'Dashboard' },
  { to: '/admin/users', label: 'Users' },
  { to: '/admin/departments', label: 'Departments' },
  { to: '/admin/services', label: 'Services' },
  { to: '/admin/payments', label: 'Payments' },
  { to: '/admin/audit', label: 'Audit Log' },
];

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public */}
        <Route element={<PublicShell />}>
          <Route path="/" element={<HomePage />} />
          <Route path="/about" element={<AboutPage />} />
          <Route path="/services" element={<ServicesPage />} />
          <Route path="/services/:code" element={<ServiceDetailPage />} />
          <Route path="/verify" element={<VerifyPage />} />
          <Route path="/verify/:referenceNumber" element={<VerifyPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
        </Route>

        {/* Citizen */}
        <Route path="/citizen" element={<ProtectedRoute roles={['CITIZEN']} />}>
          <Route element={<AppShell title="Citizen Portal" navItems={citizenNav} />}>
            <Route index element={<CitizenHome />} />
            <Route path="services" element={<CitizenServices />} />
            <Route path="services/:code" element={<CitizenServiceDetail />} />
            <Route path="applications" element={<MyApplications />} />
            <Route path="applications/:id" element={<ApplicationWorkspace />} />
            <Route path="tax" element={<TaxObligations />} />
            <Route path="notifications" element={<Notifications />} />
          </Route>
        </Route>

        {/* Officer */}
        <Route path="/officer" element={<ProtectedRoute roles={['OFFICER']} />}>
          <Route element={<AppShell title="Officer Dashboard" navItems={officerNav} />}>
            <Route index element={<OfficerHome />} />
            <Route path="queue" element={<OfficerQueue />} />
            <Route path="applications/:id" element={<OfficerReview />} />
          </Route>
        </Route>

        {/* Department Head */}
        <Route path="/department" element={<ProtectedRoute roles={['DEPARTMENT_HEAD']} />}>
          <Route element={<AppShell title="Department Head Dashboard" navItems={departmentNav} />}>
            <Route index element={<DepartmentHome />} />
            <Route path="queue" element={<DepartmentQueue />} />
            <Route path="applications/:id" element={<OfficerReview />} />
            <Route path="workload" element={<DepartmentWorkload />} />
          </Route>
        </Route>

        {/* Admin */}
        <Route path="/admin" element={<ProtectedRoute roles={['ADMIN']} />}>
          <Route element={<AppShell title="Administrator Dashboard" navItems={adminNav} />}>
            <Route index element={<AdminHome />} />
            <Route path="users" element={<AdminUsers />} />
            <Route path="departments" element={<AdminDepartments />} />
            <Route path="services" element={<AdminServices />} />
            <Route path="audit" element={<AdminAuditLog />} />
            <Route path="payments" element={<AdminPayments />} />
          </Route>
        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}
