const j = (url, opts) => fetch(url, opts).then((r) => r.json())
const post = (url, body) =>
  j(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })

export const api = {
  health: () => j('/api/health'),
  offices: () => j('/api/offices'),
  office: (id) => j(`/api/offices/${id}`),
  facilities: () => j('/api/facilities/status'),
  toolbox: () => j('/api/toolbox'),
  rooms: () => j('/api/rooms'),
  fire: (sid) => j(`/api/signals/${sid}/fire`, { method: 'POST' }),
  sendComm: (body) => post('/api/comms', body),
  sendMail: (body) => post('/api/mail', body),
  addAgent: (body) => post('/api/facilities/add-agent', body),
  overview: () => j('/api/overview'),
  reviewDecision: (id) => j(`/api/decisions/${id}/confirm`, { method: 'POST' }),
}
