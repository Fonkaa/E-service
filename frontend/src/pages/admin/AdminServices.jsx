import { useEffect, useState } from 'react';
import { api } from '../../lib/api';
import { Button, Card, Field, Input, Notice, PageHeader, Select, TextArea } from '../../components/ui';

export default function AdminServices() {
  const [services, setServices] = useState([]);
  const [depts, setDepts] = useState([]);
  const [error, setError] = useState('');
  const [msg, setMsg] = useState('');
  const [editing, setEditing] = useState(null);
  const [editForm, setEditForm] = useState({});

  const load = () =>
    Promise.all([api('/api/services/admin/all'), api('/api/admin/departments')])
      .then(([s,d])=>{ setServices(s.services); setDepts(d.departments); })
      .catch((e)=>setError(e.message));

  useEffect(()=>{load();},[]);

  const save = async () => {
    try {
      await api(`/api/services/${editing}`,{method:'PATCH',body:{...editForm, sampleFee: Number(editForm.sampleFee||0)}});
      setMsg('Service updated.'); setEditing(null); load();
    } catch(e){setError(e.message);}
  };

  const toggle = async (s) => {
    try { await api(`/api/services/${s.id}`,{method:'PATCH',body:{isEnabled:!s.isEnabled}}); load(); }
    catch(e){setError(e.message);}
  };

  return (
    <div className="space-y-6">
      <PageHeader title="Service Configuration" subtitle="Enable, disable, and configure prototype services." />
      {error&&<Notice tone="danger">{error}</Notice>}
      {msg&&<Notice tone="ok">{msg}</Notice>}
      {editing&&(
        <Card>
          <h3 className="mb-4 font-semibold">Edit service</h3>
          <div className="grid gap-3 md:grid-cols-2">
            <Field label="Name"><Input value={editForm.name||''} onChange={(e)=>setEditForm((f)=>({...f,name:e.target.value}))} /></Field>
            <Field label="Sample fee (ETB)"><Input type="number" value={editForm.sampleFee||''} onChange={(e)=>setEditForm((f)=>({...f,sampleFee:e.target.value}))} /></Field>
            <div className="md:col-span-2"><Field label="Description"><TextArea value={editForm.description||''} onChange={(e)=>setEditForm((f)=>({...f,description:e.target.value}))} rows={2} /></Field></div>
            <div className="md:col-span-2"><Field label="Instructions"><TextArea value={editForm.instructions||''} onChange={(e)=>setEditForm((f)=>({...f,instructions:e.target.value}))} rows={2} /></Field></div>
            <Field label="Department">
              <Select value={editForm.departmentId||''} onChange={(e)=>setEditForm((f)=>({...f,departmentId:e.target.value}))}>
                {depts.map((d)=><option key={d.id} value={d.id}>{d.name}</option>)}
              </Select>
            </Field>
          </div>
          <div className="mt-4 flex gap-3"><Button onClick={save}>Save</Button><Button variant="secondary" onClick={()=>setEditing(null)}>Cancel</Button></div>
        </Card>
      )}
      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="border-b bg-sand-50"><tr>{['Name','Module','Fee (ETB)','Status',''].map((h)=><th key={h} className="px-4 py-3 text-left text-xs font-semibold uppercase text-slate-500">{h}</th>)}</tr></thead>
          <tbody className="divide-y divide-slate-100">
            {services.map((s)=>(
              <tr key={s.id} className="hover:bg-sand-50">
                <td className="px-4 py-3 font-medium">{s.name}</td>
                <td className="px-4 py-3 text-xs text-slate-500">{s.moduleCode}</td>
                <td className="px-4 py-3">{Number(s.sampleFee).toFixed(2)}</td>
                <td className="px-4 py-3">
                  <span className={`status-pill ${s.isEnabled?'bg-emerald-100 text-emerald-800':'bg-slate-100 text-slate-600'}`}>{s.isEnabled?'Enabled':'Disabled'}</span>
                </td>
                <td className="px-4 py-3 flex gap-2">
                  <Button variant="secondary" className="text-xs" onClick={()=>{setEditing(s.id);setEditForm({name:s.name,sampleFee:s.sampleFee,description:s.description,instructions:s.instructions,departmentId:s.departmentId});}}>Edit</Button>
                  <Button variant={s.isEnabled?'danger':'secondary'} className="text-xs" onClick={()=>toggle(s)}>{s.isEnabled?'Disable':'Enable'}</Button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
