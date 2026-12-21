# CJCC WORLD — Victus cutover checklist

Run this **on Victus** (the Claude Desktop app there, or `claude remote-control`
in the `CJCC WORLD` folder). Every step is scripted; nothing here is manual.

## 0. Get the kit onto Victus
```
cd "C:\Users\afram\OneDrive\Documents\CJCC WORLD"
git clone https://github.com/ccheathamjr2025/ccheathamjr2025.github.io repo
# the app + kit live in repo\cjcc-world\
```

## 1. Consolidate the sources (copy-newer, never move/delete) — task step 1
PowerShell:
```
cd repo\cjcc-world\cutover
.\consolidate.ps1 -Official "C:\Users\afram\OneDrive\Documents\CJCC WORLD" `
  -Sources @("C:\Users\afram\OneDrive\CJCC_WORLD",
             "C:\Users\afram\cursor-projects\cjcc-world-pm") -DryRun   # preview
# drop -DryRun to perform it; copied files are logged to 00_SYSTEM\path-map.md
```

## 2. Bring the stack up — task step 3
```
.\run.ps1          # backend :8000, frontend :3000, SQLite, no Streamlit
```
Open http://127.0.0.1:3000 — every office loads its data.

## 3. Verify + capture evidence
```
bash verify.sh     # or hit the endpoints; writes cutover-verify.txt
```

## 4. Point at the REAL app (if replacing the reference)
- The real FastAPI app is the one already in `CJCC WORLD` on Victus; if using it
  instead of this reference, run that uvicorn and keep the Vite proxy at
  `127.0.0.1:8000` (see `frontend/vite.config.js`).
- Keep `00_SYSTEM/` as the canonical governance folder here (decision D5).

## Hard limits (do NOT cross without Cj)
- **No trades.** Tradier stays unwired; FIRE must return `submitted:false` until
  Cj confirms D1 and adds `TRADIER_*` to the encrypted vault (never the repo).
- **No public deploy.** GitHub Pages stays the only public surface; the app runs
  private on Victus. `tailscale funnel 8000` only after reviewing D4.
- **No secrets in git.** Vault is filesystem-only under OneDrive.
- **No external mail/messages.** Comms/mail are compound-internal.

## Rollback
Nothing destructive happens: consolidation only copies. The GitHub Pages
`cjcc-rooms/` surface is untouched and stays live.
