import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Button, Card, Field, Input, Notice, PageHeader, Select } from '../../components/ui';

export default function AdminUsers() {
  const [users, setUsers] = useState([]);
  const [depts, setDepts] = useState([]);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [creating, setCreating] = useState(false);
  const [form, setForm] = useState({ fullName:'', email:'', password:'', role:'OFFICER', departmentId:'', accountStatus:'ACTIVE' });
  const [editing, setEditing] = useState(null);
  const [editForm, setEditForm] = useState({});

  const load = () =>
    Promise.all([api('/api/admin/users'), api('/api/admin/departments')])
      .then(([u, d]) => { setUsers(u.users); setDepts(d.departments); })
      .catch((e) => setError(e.message));

  useEffect(() => { load(); }, []);

  const createUser = async () => {
    try {
      await api('/api/admin/users', { method: 'POST', body: { ...form, departmentId: form.departmentId || null } });
      setMsg('User created.'); setCreating(false); setForm({ fullName:'', email:'', password:'', role:'OFFICER', departmentId:'', accountStatus:'ACTIVE' }); load();
    } catch (e) { setError(e.message); }
  };

  const updateUser = async () => {
    try {
      await api(`/api/admin/users/${editing}`, { method: 'PATCH', body: { ...editForm, departmentId: editForm.departmentId || null } });
      setMsg('User updated.'); setEditing(null); load();
    } catch (e) { setError(e.message); }
  };

  const startEdit = (u) => {
    setEditing(u.id);
    setEditForm({ fullName: u.fullName, phone: u.phone||'', role: u.role, departmentId: u.departmentId||'', accountStatus: u.accountStatus });
  };

  return (
    <div className="space-y-6">
      <PageHeader title="User Management" subtitle="Create and manage platform accounts."
        action={<Button onClick={() => setCreating(!creating)}>+ New user</Button>} />
      {error && <Notice tone="danger">{error}</Notice>}
      {msg && <Notice tone="ok">{msg}</Notice>}
      {creating && (
        <Card>
          <h3 className="mb-4 font-semibold text-brand-950">Create new user</h3>
          <div className="grid gap-3 md:grid-cols-2">
            {[['Full name','fullName','text'],['Email','email','email'],['Password','password','password'],['Phone','phone','tel']].map(([l,k,t]) => (
              <Field key={k} label={l}><Input type={t} value={form[k]||''} onChange={(e) => setForm((f)=>({...f,[k]:e.target.value}))} /></Field>
            ))}
            <Field label="Role">
              <Select value={form.role} onChange={(e) => setForm((f)=>({...f,role:e.target.value}))}>
                {['CITIZEN','OFFICER','DEPARTMENT_HEAD','ADMIN'].map((r) => <option key={r} value={r}>{r.replace('_',' ')}</option>)}
              </Select>
            </Field>
            <Field label="Department">
              <Select value={form.departmentId} onChange={(e) => setForm((f)=>({...f,departmentId:e.target.value}))}>
                <option value="">— None —</option>
                {depts.map((d) => <option key={d.id} value={d.id}>{d.name}</option>)}
              </Select>
            </Field>
          </div>
          <div className="mt-4 flex gap-3">
            <Button onClick={createUser}>Create</Button>
            <Button variant="secondary" onClick={() => setCreating(false)}>Cancel</Button>
          </div>
        </Card>
      )}
      {editing && (
        <Card>
          <h3 className="mb-4 font-semibold text-brand-950">Edit user</h3>
          <div className="grid gap-3 md:grid-cols-2">
            <Field label="Full name"><Input value={editForm.fullName||''} onChange={(e) => setEditForm((f)=>({...f,fullName:e.target.value}))} /></Field>
            <Field label="Phone"><Input value={editForm.phone||''} onChange={(e) => setEditForm((f)=>({...f,phone:e.target.value}))} /></Field>
            <Field label="Role">
              <Select value={editForm.role} onChange={(e) => setEditForm((f)=>({...f,role:e.target.value}))}>
                {['CITIZEN','OFFICER','DEPARTMENT_HEAD','ADMIN'].map((r) => <option key={r} value={r}>{r.replace('_',' ')}</option>)}
              </Select>
            </Field>
            <Field label="Department">
              <Select value={editForm.departmentId||''} onChange={(e) => setEditForm((f)=>({...f,departmentId:e.target.value}))}>
                <option value="">— None —</option>
                {depts.map((d) => <option key={d.id} value={d.id}>{d.name}</option>)}
              </Select>
            </Field>
            <Field label="Account status">
              <Select value={editForm.accountStatus} onChange={(e) => setEditForm((f)=>({...f,accountStatus:e.target.value}))}>
                {['ACTIVE','DISABLED','LOCKED'].map((s) => <option key={s} value={s}>{s}</option>)}
              </Select>
            </Field>
          </div>
          <div className="mt-4 flex gap-3">
            <Button onClick={updateUser}>Save</Button>
            <Button variant="secondary" onClick={() => setEditing(null)}>Cancel</Button>
          </div>
        </Card>
      )}
      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="border-b border-slate-200 bg-sand-50">
            <tr>{['Name','Email','Role','Department','Status',''].map((h)=>(<th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">{h}</th>))}</tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {users.map((u) => (
              <tr key={u.id} className="hover:bg-sand-50">
                <td className="px-4 py-3 font-medium">{u.fullName}</td>
                <td className="px-4 py-3 text-slate-600">{u.email}</td>
                <td className="px-4 py-3"><span className="status-pill bg-slate-100 text-slate-700">{u.role.replace('_',' ')}</span></td>
                <td className="px-4 py-3 text-slate-600">{u.department?.name || '—'}</td>
                <td className="px-4 py-3"><span className={`status-pill ${u.accountStatus==='ACTIVE'?'bg-emerald-100 text-emerald-800':'bg-rose-100 text-rose-800'}`}>{u.accountStatus}</span></td>
                <td className="px-4 py-3"><Button variant="secondary" onClick={() => startEdit(u)} className="text-xs">Edit</Button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
