<# CJCC WORLD - step 1 consolidation (Windows / Victus).
   Copies anything NEWER from the secondary sources into the official folder and
   logs copied files to 00_SYSTEM\path-map.md. Copy-never-move, never deletes.

   Usage (PowerShell, on Victus):
     .\consolidate.ps1 `
        -Official "C:\Users\afram\OneDrive\Documents\CJCC WORLD" `
        -Sources @("C:\Users\afram\OneDrive\CJCC_WORLD",
                    "C:\Users\afram\cursor-projects\cjcc-world-pm")
     Add  -DryRun  to preview without copying.
#>
param(
  [Parameter(Mandatory = $true)][string]$Official,
  [Parameter(Mandatory = $true)][string[]]$Sources,
  [switch]$DryRun
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path $Official)) { throw "official folder not found: $Official" }
$sys = Join-Path $Official "00_SYSTEM"
New-Item -ItemType Directory -Force -Path $sys | Out-Null
$pathmap = Join-Path $sys "path-map.md"
if (-not (Test-Path $pathmap)) { "# path-map.md" | Out-File $pathmap -Encoding utf8 }
$stamp = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")

# robocopy: /E all subdirs, /XO exclude older (=> copy only newer/new), no /MOV, no /MIR (never deletes)
$xd = @("node_modules", ".venv", "__pycache__", ".git")
$xf = @("*.pyc", ".DS_Store")
$flags = @("/E", "/XO", "/NFL", "/NDL", "/NP", "/NJH", "/NJS", "/R:1", "/W:1")
if ($DryRun) { $flags += "/L" }

Add-Content $pathmap "`n## Consolidation run $stamp$(if($DryRun){' (DRY RUN)'})"
$total = 0
foreach ($src in $Sources) {
  if (-not (Test-Path $src)) { Add-Content $pathmap "- SKIP (source not found): ``$src``"; continue }
  Add-Content $pathmap "### from ``$src``"
  $before = @{}
  if (-not $DryRun) {
    Get-ChildItem -Recurse -File $Official -ErrorAction SilentlyContinue |
      ForEach-Object { $before[$_.FullName] = $_.LastWriteTimeUtc }
  }
  robocopy $src $Official * @flags /XD $xd /XF $xf | Out-Null
  if ($DryRun) { Add-Content $pathmap "- (dry run: see robocopy /L output in console)"; continue }
  Get-ChildItem -Recurse -File $Official -ErrorAction SilentlyContinue | ForEach-Object {
    if (-not $before.ContainsKey($_.FullName) -or $before[$_.FullName] -ne $_.LastWriteTimeUtc) {
      $rel = $_.FullName.Substring($Official.Length).TrimStart('\')
      Add-Content $pathmap "| $stamp | ``$rel`` | ``$src`` -> ``$Official`` | copy-newer |"
      $total++
    }
  }
}
Add-Content $pathmap ""
Write-Host "copied/updated $total file(s)$(if($DryRun){' (dry run)'}); logged to $pathmap"
