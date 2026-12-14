# decisions.md

**Written:** 2026-12-14 · Owning desk: Executive · Confirms: **Cj**

These are the open migration questions (from `CLAUDE_STATUS.md`, 2026-12-14).
Proposed answers are drafts. **The approved answers come from Cj.**

> **STATUS: PENDING CJ CONFIRMATION** — nothing here is active until Cj signs off.

---

### D1 — Broker switch to Tradier
**Question:** Move trade execution from Webull to Tradier?
**Proposed:** Yes. Store `TRADIER_ACCESS_TOKEN` + `TRADIER_ACCOUNT_ID` in the
encrypted project vault (never in the repo). Keep the **one-tap FIRE** flow:
OPTIMUS/TradingView stages a ticket → Cj taps FIRE → submit. **No unattended
auto-submit, ever.**
**Hard limit note:** This session placed **no broker orders and made no trades**,
and did not touch credentials. Wiring Tradier happens on Victus, by Cj.
**STATUS: PENDING CJ CONFIRMATION**

### D2 — Real 3D isometric compound: build path
**Question:** Drop a 3D-build package in `code_cursor/inbox/` for a Cursor
overnight run, **or** have Claude build the Spline fixes directly?
**Proposed:** Claude builds the Spline fixes directly (rotate monitor text, turn
chairs around, upgrade desks, add task lamps, reframe camera) — the Cursor inbox
bridge has never activated and needs someone to start Cursor locally. React Three
Fiber on the Victus GPU remains the separate long-track target.
**STATUS: PENDING CJ CONFIRMATION**

### D3 — First 3D pass scope
**Question:** Static labeled compound shell first, or straight to rotating folder
clusters inside one wing to prove interaction?
**Proposed:** Static labeled shell first (cheap, verifies camera + labels), then
rotating folder clusters in one wing.
**STATUS: PENDING CJ CONFIRMATION**

### D4 — TradingView webhook public reach
**Question:** Expose backend :8000 so TradingView alerts reach it?
**Proposed:** Run `tailscale funnel 8000` on Victus (keeps it on the tailnet
identity, no new public host). Review the exposed route before enabling.
**Hard limit note:** no public deploy performed from this session.
**STATUS: PENDING CJ CONFIRMATION**

### D5 — Where `00_SYSTEM/` is canonical
**Question:** This governance folder was staged in the GitHub repo because the
Victus official folder is unreachable from the cloud. Make Victus canonical?
**Proposed:** Yes — copy `00_SYSTEM/` into
`C:\Users\afram\OneDrive\Documents\CJCC WORLD\00_SYSTEM\` on Victus; the repo copy
is a staging/backup mirror.
**STATUS: PENDING CJ CONFIRMATION**

---

## Blocked-by (not Cj's to decide — environment)
- **Folder consolidation (task step 1)** and **running the real app with
  end-to-end office evidence (step 3)** need the Victus/MasterChief machine
  attached to a session, or a local Claude Code session on Victus. Neither is
  reachable from this cloud container. See `path-map.md`.
