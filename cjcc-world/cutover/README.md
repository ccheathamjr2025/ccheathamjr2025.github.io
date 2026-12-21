# cutover/ — Victus cutover kit

Everything needed to take CJCC WORLD live on Victus in one command, autonomously.

| File | Does | Platform |
| --- | --- | --- |
| `consolidate.ps1` | Step 1: copy-newer from the 3 sources → official folder, log to path-map | Windows |
| `consolidate.sh` | Same, for shell (WSL/mac/Linux) | shell |
| `run.ps1` | Start backend :8000 + frontend :3000 (no Streamlit) | Windows |
| `run.sh` | Same | shell |
| `verify.sh` | Hit every endpoint, confirm FIRE blocked + no secrets, write evidence | shell |
| `CHECKLIST.md` | The ordered steps + hard limits + rollback | — |

**Why this exists:** a cloud Claude session cannot reach the Victus machine, so
the consolidation and live run must happen *on Victus*. Launch Claude there (the
Desktop app, or `claude remote-control` in the `CJCC WORLD` folder) and it runs
this kit end to end — no manual file copying.

The `consolidate` logic is non-destructive (copy-newer only, never move/delete)
and was sandbox-tested; see `../EVIDENCE.md`.
