import React, { useEffect, useState } from 'react'
import { api } from './api.js'

const WING_META = {
  executive: { icon: '🏛️', dom: 'decisions' },
  operations: { icon: '🛠️', dom: 'services' },
  markets: { icon: '📈', dom: 'signals' },
  comms: { icon: '📡', dom: 'comms' },
  governance: { icon: '🔐', dom: 'vault' },
  commerce: { icon: '📦', dom: 'deals' },
  benefits: { icon: '🎖️', dom: 'claims' },
  concierge: { icon: '🧰', dom: 'jobs' },
  creative: { icon: '🎨', dom: 'products' },
  penthouse: { icon: '🌆', dom: 'tasks' },
}

function TopBar({ health, facilities }) {
  return (
    <header className="topbar">
      <div className="brand">CJCC&nbsp;WORLD <span className="tag">virtual compound</span></div>
      <div className="stack">
        {facilities?.services?.map((s) => (
          <span key={s.component} className={`chip ${s.state === 'running' ? 'ok' : 'warn'}`}>
            {s.name} · {s.bind}
          </span>
        ))}
        <span className={`chip ${health?.ok ? 'ok' : 'warn'}`}>
          {health?.ok ? 'API healthy' : 'API down'}{health ? ` · streamlit:${String(health.streamlit)}` : ''}
        </span>
      </div>
    </header>
  )
}

function OfficeCard({ o, active, onClick }) {
  const m = WING_META[o.id] || { icon: '🏢' }
  return (
    <button className={`office ${active ? 'active' : ''}`} onClick={() => onClick(o.id)}>
      <div className="office-icon">{m.icon}</div>
      <div className="office-name">{o.name}</div>
      <div className="office-sub">{o.wing}</div>
      <div className="office-meta">{o.rooms} rooms · {o.open_tasks} tasks</div>
    </button>
  )
}

function Table({ title, rows, cols }) {
  if (!rows || !rows.length) return null
  return (
    <div className="panel">
      <h4>{title} <span className="count">{rows.length}</span></h4>
      <table>
        <thead><tr>{cols.map((c) => <th key={c}>{c}</th>)}</tr></thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>{cols.map((c) => <td key={c}>{String(r[c] ?? '')}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function Rooms({ rooms }) {
  if (!rooms?.length) return null
  return (
    <div className="panel">
      <h4>Rooms <span className="count">{rooms.length}</span></h4>
      <table>
        <thead><tr><th>n</th><th>name</th><th>brief</th><th>3d</th></tr></thead>
        <tbody>
          {rooms.map((r) => (
            <tr key={r.id}>
              <td>{r.n}</td><td>{r.name}</td><td>{r.brief}</td>
              <td><a className="link" href={`https://app.spline.design/file/${r.spline_file_id}`}
                     target="_blank" rel="noreferrer">Open 3D ↗</a></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function MarketsFire({ signals, onFire, fireResult }) {
  return (
    <div className="panel">
      <h4>Trade desk — one-tap FIRE <span className="count">{signals.length}</span></h4>
      <div className="note warn">Staged only. No broker wired; nothing is ever auto-submitted.</div>
      {signals.map((s) => (
        <div key={s.id} className="signal">
          <span className="sym">{s.symbol} {s.side}</span>
          <span className="src">{s.source}</span>
          <button className="fire" onClick={() => onFire(s.id)}>FIRE</button>
          <button className="skip">SKIP</button>
        </div>
      ))}
      {fireResult && (
        <div className="note">
          FIRE tapped → <b>submitted: {String(fireResult.submitted)}</b> ({fireResult.state}). {fireResult.reason}
        </div>
      )}
    </div>
  )
}

function Compose({ onSend }) {
  const [to, setTo] = useState('ceo_avery')
  const [msg, setMsg] = useState('')
  return (
    <div className="panel">
      <h4>Send agent comm</h4>
      <div className="form">
        <input value={to} onChange={(e) => setTo(e.target.value)} placeholder="to agent" />
        <input value={msg} onChange={(e) => setMsg(e.target.value)} placeholder="message" className="grow" />
        <button className="go" disabled={!msg} onClick={() => { onSend({ from_agent: 'coo_marcus', to_agent: to, message: msg }); setMsg('') }}>Send</button>
      </div>
      <div className="note">Agent-to-agent, inside the compound. No external mail or messages.</div>
    </div>
  )
}

function AddAgent({ onAdd, result }) {
  const [id, setId] = useState('')
  const [name, setName] = useState('')
  return (
    <div className="panel">
      <h4>Facilities — add agent (gated: Cj / Avery)</h4>
      <div className="form">
        <input value={id} onChange={(e) => setId(e.target.value)} placeholder="agent id" />
        <input value={name} onChange={(e) => setName(e.target.value)} placeholder="name" className="grow" />
        <button className="go" disabled={!id || !name}
                onClick={() => onAdd({ id, name, role: 'new', wing: 'Operations', requested_by: 'ceo_avery' })}>Add</button>
      </div>
      {result && <div className="note">{result.ok ? `Added ${result.agent.id}` : (result.detail || 'error')}</div>}
    </div>
  )
}

function Overview({ o }) {
  if (!o) return null
  const tiles = [
    ['Rooms', o.rooms], ['Agents', o.agents_active], ['Desks', o.desks],
    ['Open tasks', o.open_tasks], ['Decisions pending', o.decisions_pending],
    ['Signals staged', o.signals_staged], ['Deals', o.deals], ['Claims', o.claims],
    ['Jobs', o.jobs], ['Products', o.products], ['Unread mail', o.mail_unread],
  ]
  return (
    <div className="panel">
      <h4>Command overview</h4>
      <div className="tiles">
        {tiles.map(([k, v]) => (
          <div className="tile" key={k}><div className="tv">{v}</div><div className="tk">{k}</div></div>
        ))}
      </div>
    </div>
  )
}

function ComposeMail({ onSend }) {
  const [to, setTo] = useState('cj_penthouse')
  const [subject, setSubject] = useState('')
  const [body, setBody] = useState('')
  return (
    <div className="panel">
      <h4>Compose mail (compound-internal)</h4>
      <div className="form">
        <input value={to} onChange={(e) => setTo(e.target.value)} placeholder="to" />
        <input value={subject} onChange={(e) => setSubject(e.target.value)} placeholder="subject" />
        <input value={body} onChange={(e) => setBody(e.target.value)} placeholder="body" className="grow" />
        <button className="go" disabled={!body}
                onClick={() => { onSend({ sender: 'coo_marcus', recipient: to, subject, body }); setSubject(''); setBody('') }}>Send</button>
      </div>
      <div className="note">Internal only — no external mail ever leaves the project.</div>
    </div>
  )
}

function Decisions({ rows, onReview }) {
  if (!rows?.length) return null
  return (
    <div className="panel">
      <h4>Decisions <span className="count">{rows.length}</span></h4>
      <table>
        <thead><tr><th>id</th><th>title</th><th>status</th><th></th></tr></thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.id}>
              <td>{r.id}</td><td>{r.title}</td><td>{r.status}</td>
              <td>{String(r.status).startsWith('PENDING')
                ? <button className="skip" onClick={() => onReview(r.id)}>Mark reviewed</button>
                : '✓'}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className="note warn">Canonical confirmation is Cj's; "Mark reviewed" is reference-only.</div>
    </div>
  )
}

function OfficeDetail({ data, onFire, fireResult, onSend, onAdd, addResult, onSendMail, onReview }) {
  if (!data) return <div className="detail empty">Select an office to load its data.</div>
  const m = WING_META[data.desk.id] || {}
  const dom = m.dom && data[m.dom]
  const id = data.desk.id
  return (
    <div className="detail">
      <h2>{m.icon} {data.desk.name} <span className="wing">{data.desk.wing}</span></h2>
      <p className="brief">{data.desk.brief}</p>
      <Rooms rooms={data.rooms} />
      <Table title="Agents" rows={data.agents} cols={['id', 'name', 'model', 'role']} />
      <Table title="Tasks" rows={data.tasks} cols={['title', 'status', 'owner']} />
      {id === 'markets' && dom
        ? <MarketsFire signals={dom} onFire={onFire} fireResult={fireResult} />
        : id === 'executive' && dom
        ? <Decisions rows={dom} onReview={onReview} />
        : id === 'operations' && dom
        ? <Table title="Services" rows={dom} cols={['name', 'bind', 'state']} />
        : id === 'comms' && dom
        ? <Table title="Agent comms" rows={dom} cols={['from_agent', 'to_agent', 'message']} />
        : id === 'governance' && dom
        ? <Table title="Vault (metadata only)" rows={dom} cols={['name', 'kind', 'status']} />
        : id === 'commerce' && dom
        ? <Table title="Deals" rows={dom} cols={['name', 'stage', 'value']} />
        : id === 'benefits' && dom
        ? <Table title="Claims" rows={dom} cols={['claimant', 'kind', 'stage']} />
        : id === 'concierge' && dom
        ? <Table title="Jobs" rows={dom} cols={['title', 'status', 'when_due']} />
        : id === 'creative' && dom
        ? <Table title="Products" rows={dom} cols={['title', 'channel', 'status']} />
        : null}
      {id === 'comms' && <Compose onSend={onSend} />}
      {id === 'comms' && <ComposeMail onSend={onSendMail} />}
      {id === 'operations' && <AddAgent onAdd={onAdd} result={addResult} />}
      {id === 'penthouse' && <Overview o={data.overview} />}
    </div>
  )
}

export default function App() {
  const [health, setHealth] = useState(null)
  const [facilities, setFacilities] = useState(null)
  const [offices, setOffices] = useState([])
  const [sel, setSel] = useState(null)
  const [data, setData] = useState(null)
  const [fireResult, setFireResult] = useState(null)
  const [addResult, setAddResult] = useState(null)

  useEffect(() => {
    api.health().then(setHealth)
    api.facilities().then(setFacilities)
    api.offices().then((d) => {
      setOffices(d.offices)
      if (d.offices[0]) select(d.offices[0].id)
    })
  }, [])

  function select(id) {
    setSel(id); setFireResult(null); setAddResult(null)
    api.office(id).then(setData)
  }
  const reload = () => sel && api.office(sel).then(setData)
  const onFire = (sid) => api.fire(sid).then(setFireResult)
  const onSend = (body) => api.sendComm(body).then(reload)
  const onSendMail = (body) => api.sendMail(body).then(reload)
  const onAdd = (body) => api.addAgent(body).then((r) => { setAddResult(r); reload() })
  const onReview = (id) => api.reviewDecision(id).then(reload)

  return (
    <div className="app">
      <TopBar health={health} facilities={facilities} />
      <div className="body">
        <nav className="grid">
          {offices.map((o) => (
            <OfficeCard key={o.id} o={o} active={o.id === sel} onClick={select} />
          ))}
        </nav>
        <OfficeDetail data={data} onFire={onFire} fireResult={fireResult}
                      onSend={onSend} onAdd={onAdd} addResult={addResult}
                      onSendMail={onSendMail} onReview={onReview} />
      </div>
      <footer className="foot">
        Reference build · FastAPI :8000 · Vite :3000 · SQLite · no Streamlit ·
        trade desk is one-tap-per-order, never auto-submit
      </footer>
    </div>
  )
}
