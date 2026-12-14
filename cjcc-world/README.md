# CJCC WORLD — runnable reference build

A real, runnable reference of the CJCC WORLD virtual compound:
**FastAPI (:8000) + React/Vite (:3000) + SQLite. No Streamlit.**

> **What this is / isn't.** This is a **reference implementation** built and run
> in a cloud container so the stack and the office data-flow can be proven with
> real logs and screenshots. It is **not** the live Victus app and does not hold
> real data or credentials. Copy it to
> `C:\Users\afram\OneDrive\Documents\CJCC WORLD` on Victus and point the
> frontend at the real backend to go live. Source of truth stays the Victus
> OneDrive vault.

## Run it

```bash
# backend
cd backend
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000     # seeds cjcc_world.db on startup

# frontend (second terminal)
cd frontend
npm install
npm run dev                                           # http://127.0.0.1:3000  (/api proxied to :8000)
```

## Offices (wings) and their data

10 desks, each loads end to end from one call `GET /api/offices/{desk}`:

| Office | Domain data | Lead |
| --- | --- | --- |
| Executive | 5 decisions (PENDING CJ CONFIRMATION) | Avery (Claude) |
| Operations | services / facilities status | Marcus (Grok) |
| Markets | staged signals + one-tap FIRE | OPTIMUS / Golden Eye |
| Comms | agent-to-agent messages | — |
| Governance | vault items (metadata only) | Avery + Cj |
| Commerce | deals (D6D / PW auto) | — |
| Benefits | VA claims | — |
| Concierge | jobs / leisure | — |
| Creative | Etsy POD / Shorts | — |
| Penthouse | command overview | Cj |

## API surface (documented routers)

`rooms, offices, agents, desks, tasks, mail, comms, decisions, vault, toolbox,
signals, facilities` — all under `/api`. See `EVIDENCE.md` for verified responses.

## Hard limits baked in
- **`POST /api/signals/{id}/fire` never submits a broker order** — returns
  `submitted: false`, staged for a human tap only.
- **No secrets** in the DB or repo; `vault` is metadata only.
- Nothing here deploys to a public site (dev branch only).
