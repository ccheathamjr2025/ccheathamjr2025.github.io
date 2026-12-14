# 00_SYSTEM — CJCC WORLD governance

**Written:** 2026-12-14 · **Author:** Claude (cloud session)

## What this folder is

The control plane for CJCC WORLD: who owns what, where files came from, what
decisions are pending, and where scheduled bot reports land.

## IMPORTANT — where this copy lives and why

This copy was staged in the **GitHub repo** (`ccheathamjr2025.github.io`, branch
`claude/intelligent-planck-7ofny8`), **not** in the official Victus folder.

Reason: the official project folder —
`C:\Users\afram\OneDrive\Documents\CJCC WORLD` on the **Victus** laptop — is **not
reachable from this cloud session**. The user's "MasterChief" computer is in the
Remote Control list, but it does not serve any folder (Documents, OneDrive, etc.)
to cloud sessions, and no "Victus" machine is attached. See `path-map.md`.

**System of record remains the OneDrive filesystem vault on Victus**
(`C:\Users\afram\OneDrive\cjcc\vault\`), per `CLAUDE_STATUS.md`. Copy this
`00_SYSTEM/` folder into `C:\Users\afram\OneDrive\Documents\CJCC WORLD\00_SYSTEM\`
on Victus to make it canonical there.

## Contents

| File | Role |
| --- | --- |
| `path-map.md` | Every source location + what was (and was not) copied, and why |
| `agent-ids.md` | Agent roster and IDs (existing IDs preserved; gaps flagged) |
| `owners.md` | One owning desk per file; other desks write to `_inbox/` |
| `decisions.md` | Migration questions + answers, **PENDING CJ CONFIRMATION** |
| `reports/<desk>/` | Scheduled bot reports; the COO reads these |
| `_inbox/` | Cross-desk drop box |
