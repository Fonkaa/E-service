import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Button, Card, Field, Input, Notice, PageHeader, Select } from '../../components/ui';

export default function AdminDepartments() {
  const [depts, setDepts] = useState([]);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [form, setForm] = useState({ name:'', code:'', moduleCode:'BUSINESS', description:'' });
  const [creating, setCreating] = useState(false);
  const [editing, setEditing] = useState(null);
  const [editForm, setEditForm] = useState({});

  const load = () => api('/api/admin/departments').then((d)=>setDepts(d.departments)).catch((e)=>setError(e.message));
  useEffect(()=>{load();},[]);

  const create = async () => {
    try { await api('/api/admin/departments',{method:'POST',body:form}); setMsg('Department created.'); setCreating(false); setForm({name:'',code:'',moduleCode:'BUSINESS',description:''}); load(); }
    catch(e){setError(e.message);}
  };
  const update = async () => {
    try { await api(`/api/admin/departments/${editing}`,{method:'PATCH',body:editForm}); setMsg('Department updated.'); setEditing(null); load(); }
    catch(e){setError(e.message);}
  };

  return (
    <div className="space-y-6">
      <PageHeader title="Department Management" action={<Button onClick={()=>setCreating(!creating)}>+ New department</Button>} />
      {error&&<Notice tone="danger">{error}</Notice>}
      {msg&&<Notice tone="ok">{msg}</Notice>}
      {creating&&(
        <Card>
          <h3 className="mb-4 font-semibold">Create department</h3>
          <div className="grid gap-3 md:grid-cols-2">
            <Field label="Name"><Input value={form.name} onChange={(e)=>setForm((f)=>({...f,name:e.target.value}))} /></Field>
            <Field label="Code (unique)"><Input value={form.code} onChange={(e)=>setForm((f)=>({...f,code:e.target.value}))} /></Field>
            <Field label="Module">
              <Select value={form.moduleCode} onChange={(e)=>setForm((f)=>({...f,moduleCode:e.target.value}))}>
                {['BUSINESS','LAND','EMPLOYMENT','DOCUMENT'].map((m)=><option key={m} value={m}>{m}</option>)}
              </Select>
            </Field>
            <Field label="Description"><Input value={form.description} onChange={(e)=>setForm((f)=>({...f,description:e.target.value}))} /></Field>
          </div>
          <div className="mt-4 flex gap-3"><Button onClick={create}>Create</Button><Button variant="secondary" onClick={()=>setCreating(false)}>Cancel</Button></div>
        </Card>
      )}
      {editing&&(
        <Card>
          <h3 className="mb-4 font-semibold">Edit department</h3>
          <div className="grid gap-3 md:grid-cols-2">
            <Field label="Name"><Input value={editForm.name||''} onChange={(e)=>setEditForm((f)=>({...f,name:e.target.value}))} /></Field>
            <Field label="Description"><Input value={editForm.description||''} onChange={(e)=>setEditForm((f)=>({...f,description:e.target.value}))} /></Field>
          </div>
          <div className="mt-4 flex gap-3"><Button onClick={update}>Save</Button><Button variant="secondary" onClick={()=>setEditing(null)}>Cancel</Button></div>
        </Card>
      )}
      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="border-b bg-sand-50"><tr>{['Name','Code','Module','Users','Services',''].map((h)=><th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase text-slate-500">{h}</th>)}</tr></thead>
          <tbody className="divide-y divide-slate-100">
            {depts.map((d)=>(
              <tr key={d.id} className="hover:bg-sand-50">
                <td className="px-4 py-3 font-medium">{d.name}</td>
                <td className="px-4 py-3 font-mono text-xs">{d.code}</td>
                <td className="px-4 py-3">{d.moduleCode}</td>
                <td className="px-4 py-3">{d._count?.users ?? 0}</td>
                <td className="px-4 py-3">{d._count?.services ?? 0}</td>
                <td className="px-4 py-3"><Button variant="secondary" onClick={()=>{setEditing(d.id);setEditForm({name:d.name,description:d.description||''});}} className="text-xs">Edit</Button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
