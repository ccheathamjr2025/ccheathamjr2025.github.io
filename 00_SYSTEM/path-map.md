# path-map.md

**Written:** 2026-12-14 · Maintained by: Governance desk

Log of every source location and what moved into the official folder. Per the
task, files are **copied, never moved or deleted**.

---

## Official project folder (target / source of truth)

`C:\Users\afram\OneDrive\Documents\CJCC WORLD`  (Victus laptop)

- Remote: `masterchief.tail24a311.ts.net` (Tailscale)
- OneDrive vault / system of record: `C:\Users\afram\OneDrive\cjcc\vault\`
- Google Drive mirror: https://drive.google.com/drive/folders/1mpohSqMYfwgoIM7cEPSAKUbYccK5SZ_d

## Secondary sources to merge in (copy newer → official)

| Source | Reachable from this cloud session? |
| --- | --- |
| `C:\Users\afram\OneDrive\CJCC_WORLD` | ❌ No |
| `C:\Users\afram\cursor-projects\cjcc-world-pm` | ❌ No |

---

## Copy log

| When | File | From → To | By | Notes |
| --- | --- | --- | --- | --- |
| — | — | — | — | **No files copied yet. The copy step is BLOCKED — see below.** |

### Why the copy step is blocked

The three Windows paths above live on the **Victus / MasterChief** machine. This
session runs in an isolated **Linux cloud container**. `list_computer_folders`
reports every folder on "MasterChief" as `not_available` (the computer does not
offer folders to cloud sessions), and there is no "Victus" machine attached. So
from here I **cannot** read `OneDrive\Documents\CJCC WORLD`, `OneDrive\CJCC_WORLD`,
or `cursor-projects\cjcc-world-pm`, and therefore cannot copy between them.

**To unblock (choose one):**
1. On Victus, open the Claude desktop app → Settings → Claude Code → Remote
   Control, and share the `CJCC WORLD` folder (and update the app if it is too old
   to serve that folder). Then a cloud session can attach and do the copy with a
   full log here.
2. Or run this consolidation in a **local Claude Code session on Victus**, where
   all three paths are directly on disk.

---

## What IS reachable from here (read-only), for reference

### A. GitHub repo `ccheathamjr2025.github.io`
The public "temporary surface" only — not the app:
```
index.html                 STORYWRITER26 landing + privacy/terms
cjcc-rooms/index.html       Compound rooms UI (Spline viewer + catalog)
cjcc-rooms/rooms.json       14-room catalog
cjcc-rooms/api/{rooms,command,index}.json   static JSON "API" stubs
00_SYSTEM/                  this governance folder (new)
```

### B. Google Drive mirror (`CJCC WORLD`, source-of-truth mirror)
Readable via the Drive connector. Observed (not exhaustive):
- `CLAUDE_STATUS.md` — handoff status, **modified 2026-12-14 14:18Z** (newest)
- `cjcc_world.db` — SQLite DB, ~77 KB, modified 2026-12-14 02:44Z
- `code_cursor/` handoff desk (inbox/outbox/work) — empty
- Git objects (`HEAD`, refs) for branch `cjcc-fastapi-foundation-bdee`
- Vendored Python bytecode (`*.cpython-314.pyc`): `desks`, `tools`,
  `model_router`, anthropic SDK web_search/web_fetch params, etc.

> The mirror is a **backup mirror** (compiled `.pyc` + git plumbing), not clean
> source. It is not a safe base to reconstruct a runnable app from. Clean `.py`
> source lives in the Victus official folder.
