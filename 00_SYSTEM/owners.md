# owners.md

**Written:** 2026-12-14 · Maintained by: Governance desk

Rule: **one owning desk per file.** Only the owning desk edits a file in place.
Any other desk that wants a change drops it in `_inbox/` for the owner to apply.

## Desks

| Desk | Owns (wing / area) | Lead agent |
| --- | --- | --- |
| Executive | CEO decisions, briefings, `decisions.md` | Avery (`ceo_avery`) |
| Operations | run-the-compound, facilities, agent lifecycle, reads all `reports/` | Marcus (`coo_marcus`) |
| Markets | Trading Desk, signals, OPTIMUS, Golden Eye | OPTIMUS / Golden Eye |
| Comms | Communications Hub: inbox, briefings, outbound | — |
| Governance | `00_SYSTEM/*` (this folder), vault policy, keys | Avery + Cj (gate) |
| Commerce | D6D (Deep 6 Deals) | — |
| Benefits | VA Navigator | — |
| Concierge | Life / Handyman | — |
| Creative | Etsy POD, Shorts / STORYWRITER26 | — |
| Penthouse | Cj's private residence/command; FIRE approval | Cj (`cj_penthouse`) |

## File ownership (current reachable repo files)

| Path | Owning desk |
| --- | --- |
| `00_SYSTEM/path-map.md` | Governance |
| `00_SYSTEM/agent-ids.md` | Governance |
| `00_SYSTEM/owners.md` | Governance |
| `00_SYSTEM/decisions.md` | Executive (Cj confirms) |
| `00_SYSTEM/reports/<desk>/` | the named desk (write); Operations reads |
| `cjcc-rooms/` (public surface) | Governance (public-facing; Cj gate to change) |
| `index.html` (STORYWRITER26) | Creative |

## Cross-desk writes
Need to change a file you don't own → create
`_inbox/<YYYY-MM-DD>_<from-desk>_to_<owner-desk>_<topic>.md` describing the change.
The owner applies it and deletes the inbox note.
