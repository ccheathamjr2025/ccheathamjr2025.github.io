#!/usr/bin/env bash
# CJCC WORLD - bring the stack up (backend :8000 + frontend :3000). No Streamlit.
# Run from the cjcc-world/ folder (or set CJCC_ROOT to it).
set -euo pipefail
ROOT="${CJCC_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"

echo "[1/3] backend deps"
cd "$ROOT/backend"
python3 -m venv .venv 2>/dev/null || true
# shellcheck disable=SC1091
. .venv/bin/activate
pip install -q -r requirements.txt

echo "[2/3] start backend :8000"
(uvicorn app.main:app --host 127.0.0.1 --port 8000 > /tmp/cjcc-backend.log 2>&1 &)
sleep 3
curl -fs http://127.0.0.1:8000/api/health && echo " <- backend healthy"

echo "[3/3] frontend :3000"
cd "$ROOT/frontend"
npm install --no-fund --no-audit
echo "starting Vite (Ctrl-C to stop) -> http://127.0.0.1:3000"
npm run dev
