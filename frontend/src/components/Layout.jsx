import { Link, NavLink, Outlet, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { homePathForRole } from '../lib/status';
import { useEffect, useState } from 'react';
import { api } from '../lib/api';

function NavItem({ to, children }) {
  return (
    <NavLink
      to={to}
      className={({ isActive }) =>
        `rounded-md px-3 py-2 text-sm font-medium transition ${
          isActive ? 'bg-white/15 text-white' : 'text-white/80 hover:bg-white/10 hover:text-white'
        }`
      }
    >
      {children}
    </NavLink>
  );
}

export function PublicShell() {
  const { user, logout } = useAuth();
  return (
    <div className="min-h-screen">
      <header className="border-b border-white/10 bg-brand-950 text-white">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-4 px-4 py-4">
          <Link to="/" className="font-display text-lg font-semibold tracking-tight">
            Adama E-Government Service Platform
          </Link>
          <nav className="flex flex-wrap items-center gap-1">
            <NavItem to="/">Home</NavItem>
            <NavItem to="/about">About</NavItem>
            <NavItem to="/services">Services</NavItem>
            <NavItem to="/verify">Verify Document</NavItem>
            {user ? (
              <>
                <NavItem to={homePathForRole(user.role)}>Dashboard</NavItem>
                <button
                  type="button"
                  onClick={logout}
                  className="rounded-md px-3 py-2 text-sm text-white/80 hover:bg-white/10"
                >
                  Log out
                </button>
              </>
            ) : (
              <>
                <NavItem to="/login">Login</NavItem>
                <Link
                  to="/register"
                  className="ml-1 rounded-md bg-accent-500 px-3 py-2 text-sm font-semibold text-white hover:bg-accent-600"
                >
                  Register
                </Link>
              </>
            )}
          </nav>
        </div>
      </header>
      <main>
        <Outlet />
      </main>
      <footer className="mt-16 border-t border-brand-900/10 bg-white/70">
        <div className="mx-auto max-w-6xl px-4 py-8 text-sm text-slate-600">
          <p className="font-medium text-brand-900">Academic prototype for Adama City, Ethiopia</p>
          <p className="mt-1">
            Sample data and simulated payments only. Not an official government deployment and not
            connected to real banking or government databases.
          </p>
        </div>
      </footer>
    </div>
  );
}

export function AppShell({ title, navItems }) {
  const { user, logout } = useAuth();
  const [unread, setUnread] = useState(0);

  useEffect(() => {
    if (!user) return;
    const load = () =>
      api('/api/notifications?unreadOnly=true')
        .then((d) => setUnread(d.unread || 0))
        .catch(() => {});
    load();
    const id = setInterval(load, 30000);
    return () => clearInterval(id);
  }, [user]);
  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[260px_1fr]">
      <aside className="bg-brand-950 text-white">
        <div className="border-b border-white/10 px-5 py-5">
          <p className="font-display text-base font-semibold">Adama E-Gov</p>
          <p className="mt-1 text-xs text-white/60">Academic prototype</p>
        </div>
        <nav className="flex flex-col gap-1 p-3">
          {navItems.map((item) => (
            <NavItem key={item.to} to={item.to}>
              {item.label}
              {item.to.endsWith('/notifications') && unread > 0 && (
                <span className="ml-2 rounded-full bg-accent-500 px-2 py-0.5 text-xs font-bold text-white">{unread}</span>
              )}
            </NavItem>
          ))}
        </nav>
        <div className="mt-auto border-t border-white/10 p-4 text-sm text-white/70">
          <p className="font-medium text-white">{user?.fullName}</p>
          <p className="text-xs">{user?.role?.replaceAll('_', ' ')}</p>
          <button type="button" onClick={logout} className="mt-3 text-xs underline">
            Log out
          </button>
        </div>
      </aside>
      <div>
        <header className="border-b border-brand-900/10 bg-white/80 px-6 py-4 backdrop-blur">
          <h1 className="font-display text-xl font-semibold text-brand-950">{title}</h1>
        </header>
        <main className="px-4 py-6 sm:px-6">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
