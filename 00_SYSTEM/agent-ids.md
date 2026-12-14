# agent-ids.md

**Written:** 2026-12-14 · Maintained by: Governance desk

> ⚠️ **Existing agent IDs must be preserved.** The canonical roster lives in the
> Victus vault (`C:\Users\afram\OneDrive\cjcc\vault\`) and the backend
> `facilities` router / `desks` module. This file is a **reconstruction from
> reachable sources** (`CLAUDE_STATUS.md`, `cjcc-rooms/api/command.json`) and must
> be reconciled against the real vault file before it is treated as canonical. Do
> **not** renumber or reissue any ID that already exists on Victus.

## Agents (from CLAUDE_STATUS.md)

| id | Name | Model | Wing / role |
| --- | --- | --- | --- |
| `ceo_avery` | Avery | Claude | CEO — decision room (Executive) |
| `coo_marcus` | Marcus | Grok | COO — runs the compound; reads `reports/` |
| `golden_eye` | Golden Eye | Grok | 0DTE options flow (Markets) |
| `optimus` | OPTIMUS | Claude | Options strategy engine (Markets) |
| `cj_penthouse` | Cj | — (principal) | Owner / Penthouse; FIRE approver |

`ceo_avery` and `cj_penthouse` are the **facilities gate** (per `command.json`:
only they may add/rename/retire agents).

## Agent-to-agent comms
Claude, Grok, Gemini are wired through their APIs inside the app
(Communications Hub wing).

## Confirmed-unknown (need the real vault file)
- Exact string IDs if they differ from the slugs above.
- Any Gemini-backed agent's ID.
- Per-agent `model` pin strings (e.g. exact `claude-*` / Grok / Gemini IDs).

*When the Victus vault roster is reachable, replace this table with it verbatim.*
