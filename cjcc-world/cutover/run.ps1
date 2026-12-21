<# CJCC WORLD - bring the stack up on Victus (backend :8000 + frontend :3000). No Streamlit.
   Usage (PowerShell, from the cjcc-world folder):
     .\cutover\run.ps1
#>
param([string]$Root = (Resolve-Path "$PSScriptRoot\..").Path)
$ErrorActionPreference = "Stop"

Write-Host "[1/3] backend deps"
Set-Location "$Root\backend"
if (-not (Test-Path ".venv")) { python -m venv .venv }
& ".venv\Scripts\python.exe" -m pip install -q -r requirements.txt

Write-Host "[2/3] start backend :8000"
Start-Process -WindowStyle Hidden -FilePath ".venv\Scripts\python.exe" `
  -ArgumentList "-m","uvicorn","app.main:app","--host","127.0.0.1","--port","8000"
Start-Sleep -Seconds 3
try { (Invoke-RestMethod http://127.0.0.1:8000/api/health).ok | Out-Null; Write-Host "backend healthy" }
catch { Write-Warning "backend not responding yet; check the window" }

Write-Host "[3/3] frontend :3000"
Set-Location "$Root\frontend"
npm install --no-fund --no-audit
Write-Host "starting Vite -> http://127.0.0.1:3000  (Ctrl-C to stop)"
npm run dev
