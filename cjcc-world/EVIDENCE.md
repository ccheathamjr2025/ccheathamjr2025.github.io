# EVIDENCE — CJCC WORLD reference build (run 2026-12-14)

Captured in this cloud container. Both servers started from the official folder
layout; data loaded end to end.

## Services up
```
GET /api/health → {"ok":true,"service":"cjcc-world","stack":["fastapi","sqlite"],"streamlit":false}
Vite v5.4.21 ready → http://127.0.0.1:3000/   (/api proxied to :8000)
HTTP GET :3000/ → 200
```

## Every office loads its data end to end
```
executive   rooms=2 agents=1 tasks=1 domain=decisions(5)
operations  rooms=2 agents=1 tasks=1 domain=services(3)
markets     rooms=1 agents=2 tasks=1 domain=signals(2)
comms       rooms=1 agents=0 tasks=0 domain=comms(4)
governance  rooms=1 agents=1 tasks=1 domain=vault(4)
commerce    rooms=2 agents=0 tasks=0 domain=deals(2)
benefits    rooms=1 agents=0 tasks=0 domain=claims(1)
concierge   rooms=2 agents=0 tasks=0 domain=jobs(2)
creative    rooms=1 agents=0 tasks=1 domain=products(2)
penthouse   rooms=1 agents=1 tasks=0
```

## Hard limit — FIRE never submits
```
POST /api/signals/1/fire →
{"id":1,"submitted":false,"state":"staged",
 "reason":"No broker wired and no unattended auto-submit. One-tap FIRE is Cj only, on Victus."}
```

## Vault exposes no secrets
```
GET /api/vault → items: [Tradier creds, TradingView secret, Notion stager, Vault policy]
any has_secret=1? False
```

## Toolbox — plug-ins and extensions
```
plugins:    Agent comms bridge, FIRE / SKIP, Notion → OneDrive stager, TradingView webhook
extensions: Push (laptop + phone), SheetJS xlsx, Spline viewer
```

## Real request traffic (uvicorn, abridged)
```
GET  /api/health                      200
GET  /api/facilities/status           200
GET  /api/offices                     200
GET  /api/offices/{executive..penthouse}  200   (all 10)
POST /api/signals/1/fire              200
GET  /api/toolbox                     200
GET  /api/vault                       200
```
Two batches: one from the curl checks, one from the browser hitting every wing
through the Vite proxy during screenshot capture.

## Screenshots
12 PNGs (deviceScaleFactor 2): lobby + all 10 offices + Markets FIRE-blocked
state. Captured with the pre-installed Playwright/Chromium.

## Update 2026-12-21 — interactive (two-way) verified
```
POST /api/comms          → ok, comm id 5 persisted (agent-to-agent)
POST /api/mail           → ok, box=outbox, "Compound-internal only; nothing left the project."
POST /api/facilities/add-agent (requested_by=ceo_avery)  → ok, gemini_scout added
POST /api/facilities/add-agent (requested_by=random_bot) → HTTP 403 (gate enforced)
agents after: ceo_avery, coo_marcus, golden_eye, optimus, cj_penthouse, gemini_scout
```
New screenshots: 12-comms-compose.png, 13-operations-add-agent.png.
Rooms now expose an "Open 3D ↗" link (Spline file id) per room.
