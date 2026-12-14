const j = (url, opts) => fetch(url, opts).then((r) => r.json())

export const api = {
  health: () => j('/api/health'),
  offices: () => j('/api/offices'),
  office: (id) => j(`/api/offices/${id}`),
  facilities: () => j('/api/facilities/status'),
  toolbox: () => j('/api/toolbox'),
  rooms: () => j('/api/rooms'),
  fire: (sid) => j(`/api/signals/${sid}/fire`, { method: 'POST' }),
}
