"""CJCC WORLD — SQLite data layer (reference build).

Single-file SQLite store. Schema + idempotent seed so every office has data
that loads end to end. No secrets live here: the vault table holds metadata
only (names, owners, status) — never key material.
"""
from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.environ.get(
    "CJCC_DB_PATH",
    os.path.join(os.path.dirname(os.path.dirname(__file__)), "cjcc_world.db"),
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS agents (
  id TEXT PRIMARY KEY, name TEXT, model TEXT, wing TEXT, role TEXT,
  status TEXT DEFAULT 'active', gate INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS desks (
  id TEXT PRIMARY KEY, name TEXT, wing TEXT, lead_agent TEXT, brief TEXT
);
CREATE TABLE IF NOT EXISTS rooms (
  id TEXT PRIMARY KEY, n INTEGER, name TEXT, wing TEXT, brief TEXT,
  desk TEXT, spline_file_id TEXT, locked INTEGER DEFAULT 1
);
CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT, desk TEXT, title TEXT,
  status TEXT DEFAULT 'open', owner TEXT, created_at TEXT
);
CREATE TABLE IF NOT EXISTS mail (
  id INTEGER PRIMARY KEY AUTOINCREMENT, box TEXT, sender TEXT, recipient TEXT,
  subject TEXT, body TEXT, unread INTEGER DEFAULT 1, created_at TEXT
);
CREATE TABLE IF NOT EXISTS comms (
  id INTEGER PRIMARY KEY AUTOINCREMENT, from_agent TEXT, to_agent TEXT,
  channel TEXT, message TEXT, created_at TEXT
);
CREATE TABLE IF NOT EXISTS decisions (
  id TEXT PRIMARY KEY, title TEXT, question TEXT, proposed TEXT,
  status TEXT DEFAULT 'PENDING CJ CONFIRMATION', owner_desk TEXT
);
CREATE TABLE IF NOT EXISTS vault_items (
  id TEXT PRIMARY KEY, name TEXT, kind TEXT, owner_desk TEXT,
  status TEXT, note TEXT, has_secret INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS tools (
  id TEXT PRIMARY KEY, name TEXT, kind TEXT, surface TEXT,
  enabled INTEGER DEFAULT 1, note TEXT
);
CREATE TABLE IF NOT EXISTS signals (
  id INTEGER PRIMARY KEY AUTOINCREMENT, source TEXT, symbol TEXT, side TEXT,
  note TEXT, staged INTEGER DEFAULT 1, fired INTEGER DEFAULT 0, created_at TEXT
);
CREATE TABLE IF NOT EXISTS deals (
  id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, stage TEXT, value TEXT, note TEXT
);
CREATE TABLE IF NOT EXISTS claims (
  id INTEGER PRIMARY KEY AUTOINCREMENT, claimant TEXT, kind TEXT, stage TEXT, note TEXT
);
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, status TEXT, when_due TEXT, note TEXT
);
CREATE TABLE IF NOT EXISTS products (
  id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, channel TEXT, status TEXT, note TEXT
);
CREATE TABLE IF NOT EXISTS facilities_status (
  component TEXT PRIMARY KEY, name TEXT, bind TEXT, state TEXT
);
"""

ROOMS = [
    ("trading-desk", 1, "Trading Desk", "Markets", "Live tape, risk, and execution floor.", "markets", "7bcc015b-b74d-4600-bd1f-061cedfa7ba6"),
    ("cjs-penthouse", 2, "Cj's Penthouse", "Residence", "Private residence and command overlook.", "penthouse", "e95e59de-4c4a-4f20-b165-0101bfe2fe16"),
    ("ceo-office", 3, "CEO Office", "Executive", "Avery / CEO decision room.", "executive", "c7f700e0-5181-465b-bb05-d606379bf35c"),
    ("communications-hub", 4, "Communications Hub", "Comms", "Inbox, briefings, and outbound desk.", "comms", "d108b36a-5e31-4550-87e6-9416a5741341"),
    ("executive-tier", 5, "Executive Tier", "Executive", "C-suite corridor and briefing suite.", "executive", "b8091f6a-826c-43a3-a30d-5d1ecc09983e"),
    ("operations-hq", 6, "Operations HQ", "Operations", "Facilities, agents, and run-the-compound.", "operations", "58430d52-0656-4939-a6a1-839937c83a87"),
    ("d6d-commerce", 7, "D6D Commerce", "Commerce", "Deep 6 Deals commercial wing.", "commerce", "ab8c7ccc-dfd1-4249-87a7-614bc7cf036d"),
    ("va-navigator", 8, "VA Navigator", "Benefits", "VA claims and navigator workbench.", "benefits", "b0dbac88-85a5-4191-95dc-7b078566db30"),
    ("life-handyman", 9, "Life / Handyman", "Concierge", "Household, concierge, and field jobs.", "concierge", "7d98d0cc-7876-41d4-aef2-320bf7769bc3"),
    ("pga-golf", 10, "PGA Golf", "Leisure", "Golf simulator and club lounge.", "concierge", "badd76ea-52d7-4c0c-a862-868fbe5e7ce1"),
    ("pw-auto-quoter", 11, "PW Auto-Quoter", "Auto", "Parts / wholesale auto quoting.", "commerce", "6eb9db46-a52d-47c5-86e4-8928c2d16a00"),
    ("etsy-pod", 12, "Etsy POD", "Creative", "Print-on-demand and shorts studio.", "creative", "7d591090-320e-448e-8825-6949212beebd"),
    ("governance-vault", 13, "Governance / Vault", "Governance", "Vault spokes, keys, and policy.", "governance", "b70b8174-75c1-40fe-97be-99621f4bc1b5"),
    ("compound-lobby", 14, "Compound Lobby", "Arrival", "Front door of the compound.", "operations", "5069e897-380c-488d-8226-7ba6575a94ff"),
]

AGENTS = [
    ("ceo_avery", "Avery", "claude", "Executive", "CEO — decision room", "active", 1),
    ("coo_marcus", "Marcus", "grok", "Operations", "COO — runs the compound", "active", 0),
    ("golden_eye", "Golden Eye", "grok", "Markets", "0DTE options flow", "active", 0),
    ("optimus", "OPTIMUS", "claude", "Markets", "Options strategy engine", "active", 0),
    ("cj_penthouse", "Cj", "principal", "Residence", "Owner / FIRE approver", "active", 1),
]

DESKS = [
    ("executive", "Executive", "Executive", "ceo_avery", "CEO decisions, briefings."),
    ("operations", "Operations", "Operations", "coo_marcus", "Run-the-compound, facilities, agents."),
    ("markets", "Markets", "Markets", "optimus", "Trading desk, signals, strategy."),
    ("comms", "Comms", "Comms", "", "Inbox, briefings, outbound."),
    ("governance", "Governance", "Governance", "ceo_avery", "Vault policy, keys, 00_SYSTEM."),
    ("commerce", "Commerce", "Commerce", "", "Deep 6 Deals, auto quoting."),
    ("benefits", "Benefits", "Benefits", "", "VA claims navigator."),
    ("concierge", "Concierge", "Concierge", "", "Household, handyman, leisure."),
    ("creative", "Creative", "Creative", "", "Etsy POD, Shorts studio."),
    ("penthouse", "Penthouse", "Residence", "cj_penthouse", "Private command overlook."),
]

DECISIONS = [
    ("D1", "Broker switch to Tradier", "Move trade execution from Webull to Tradier?",
     "Yes. Store Tradier creds in encrypted vault (not repo). Keep one-tap FIRE; no unattended auto-submit.", "markets"),
    ("D2", "Real 3D compound build path", "Cursor overnight package, or Claude builds Spline fixes directly?",
     "Claude builds Spline fixes directly; React Three Fiber on Victus GPU stays the long track.", "operations"),
    ("D3", "First 3D pass scope", "Static labeled shell first, or rotating folder clusters in one wing?",
     "Static labeled shell first, then rotating folder clusters.", "operations"),
    ("D4", "TradingView webhook reach", "Expose backend :8000 for TradingView alerts?",
     "Run tailscale funnel 8000 on Victus; review route before enabling.", "markets"),
    ("D5", "Canonical 00_SYSTEM location", "Make Victus the canonical home for 00_SYSTEM?",
     "Yes; repo copy is staging/backup mirror.", "governance"),
]

VAULT = [
    ("v-tradier", "Tradier API credentials", "broker-cred", "governance", "awaiting", "Goes in encrypted vault on Victus once obtained. NOT stored here.", 0),
    ("v-tv-webhook", "TradingView webhook secret", "webhook-cred", "markets", "awaiting", "Metadata only.", 0),
    ("v-notion", "Notion → OneDrive stager token", "stager-cred", "governance", "present-on-victus", "Metadata only; lives in OneDrive vault.", 0),
    ("v-policy", "Vault policy", "policy", "governance", "active", "Filesystem vault under OneDrive is system of record; one owning desk per file.", 0),
]

TOOLS = [
    ("t-tradingview", "TradingView webhook", "plugin", "signals", 1, "Stages signals into Markets desk."),
    ("t-fire", "FIRE / SKIP", "plugin", "trade-desk", 1, "Per-tap confirm. No unattended submit."),
    ("t-push", "Push (laptop + phone)", "extension", "notify", 1, "PWA push to Cj."),
    ("t-notion-stager", "Notion → OneDrive stager", "plugin", "vault", 1, "Notion as input only."),
    ("t-spline", "Spline viewer", "extension", "rooms", 1, "3D room preview embeds."),
    ("t-xlsx", "SheetJS xlsx", "extension", "client", 1, "Client-side only; files never leave browser."),
    ("t-comms-bridge", "Agent comms bridge", "plugin", "comms", 1, "Claude/Grok/Gemini via their APIs."),
]

FACILITIES = [
    ("fastapi", "FastAPI", "localhost:8000", "running"),
    ("vite", "Vite", "localhost:3000", "running"),
    ("sqlite", "SQLite", "cjcc_world.db", "running"),
]


@contextmanager
def conn():
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    try:
        yield c
        c.commit()
    finally:
        c.close()


def init_db() -> None:
    with conn() as c:
        c.executescript(SCHEMA)


def _empty(c, table) -> bool:
    return c.execute(f"SELECT COUNT(*) AS n FROM {table}").fetchone()["n"] == 0


def seed() -> None:
    now = "2026-12-14T00:00:00Z"
    with conn() as c:
        if _empty(c, "rooms"):
            c.executemany(
                "INSERT INTO rooms(id,n,name,wing,brief,desk,spline_file_id) VALUES(?,?,?,?,?,?,?)",
                ROOMS,
            )
        if _empty(c, "agents"):
            c.executemany(
                "INSERT INTO agents(id,name,model,wing,role,status,gate) VALUES(?,?,?,?,?,?,?)",
                AGENTS,
            )
        if _empty(c, "desks"):
            c.executemany(
                "INSERT INTO desks(id,name,wing,lead_agent,brief) VALUES(?,?,?,?,?)", DESKS
            )
        if _empty(c, "decisions"):
            c.executemany(
                "INSERT INTO decisions(id,title,question,proposed,owner_desk) VALUES(?,?,?,?,?)",
                DECISIONS,
            )
        if _empty(c, "vault_items"):
            c.executemany(
                "INSERT INTO vault_items(id,name,kind,owner_desk,status,note,has_secret) VALUES(?,?,?,?,?,?,?)",
                VAULT,
            )
        if _empty(c, "tools"):
            c.executemany(
                "INSERT INTO tools(id,name,kind,surface,enabled,note) VALUES(?,?,?,?,?,?)",
                TOOLS,
            )
        if _empty(c, "facilities_status"):
            c.executemany(
                "INSERT INTO facilities_status(component,name,bind,state) VALUES(?,?,?,?)",
                FACILITIES,
            )
        if _empty(c, "tasks"):
            c.executemany(
                "INSERT INTO tasks(desk,title,status,owner,created_at) VALUES(?,?,?,?,?)",
                [
                    ("operations", "Confirm private serve on Victus", "open", "coo_marcus", now),
                    ("markets", "Stage OPTIMUS 0DTE ticket for review", "open", "optimus", now),
                    ("executive", "Review 5 pending migration decisions", "open", "ceo_avery", now),
                    ("governance", "Reconcile agent-ids with vault roster", "open", "ceo_avery", now),
                    ("creative", "Queue next STORYWRITER26 short", "open", "", now),
                ],
            )
        if _empty(c, "mail"):
            c.executemany(
                "INSERT INTO mail(box,sender,recipient,subject,body,unread,created_at) VALUES(?,?,?,?,?,?,?)",
                [
                    ("inbox", "optimus", "cj_penthouse", "0DTE setup staged", "Ticket staged, awaiting FIRE tap. No auto-submit.", 1, now),
                    ("inbox", "coo_marcus", "cj_penthouse", "Compound status", "All 3 services up on reference host. 14 rooms loaded.", 1, now),
                    ("inbox", "ceo_avery", "cj_penthouse", "Decisions need you", "5 migration decisions PENDING CJ CONFIRMATION.", 1, now),
                    ("outbox", "cj_penthouse", "optimus", "Hold", "Do not fire until Tradier confirmed.", 0, now),
                ],
            )
        if _empty(c, "comms"):
            c.executemany(
                "INSERT INTO comms(from_agent,to_agent,channel,message,created_at) VALUES(?,?,?,?,?)",
                [
                    ("ceo_avery", "coo_marcus", "ops", "Bring the compound up and verify every wing loads.", now),
                    ("coo_marcus", "ceo_avery", "ops", "All wings green on reference host. Evidence attached.", now),
                    ("golden_eye", "optimus", "markets", "0DTE flow flagged; staging for review only.", now),
                    ("optimus", "cj_penthouse", "markets", "Ticket staged. Your tap required.", now),
                ],
            )
        if _empty(c, "signals"):
            c.executemany(
                "INSERT INTO signals(source,symbol,side,note,staged,fired,created_at) VALUES(?,?,?,?,?,?,?)",
                [
                    ("tradingview", "SPY", "call", "0DTE momentum. STAGED ONLY — requires Cj FIRE tap.", 1, 0, now),
                    ("optimus", "QQQ", "put", "Hedge leg. STAGED ONLY.", 1, 0, now),
                ],
            )
        if _empty(c, "deals"):
            c.executemany(
                "INSERT INTO deals(name,stage,value,note) VALUES(?,?,?,?)",
                [
                    ("Deep 6 — pallet lot A", "sourcing", "$4,200", "Auto parts wholesale."),
                    ("PW auto quote #1182", "quoted", "$860", "Awaiting buyer."),
                ],
            )
        if _empty(c, "claims"):
            c.executemany(
                "INSERT INTO claims(claimant,kind,stage,note) VALUES(?,?,?,?)",
                [("Cj", "VA disability", "evidence-gathering", "Navigator workbench tracking.")],
            )
        if _empty(c, "jobs"):
            c.executemany(
                "INSERT INTO jobs(title,status,when_due,note) VALUES(?,?,?,?)",
                [
                    ("Garage shelving install", "scheduled", "2026-12-18", "Field job."),
                    ("Tee time — PGA sim", "booked", "2026-12-15", "Leisure."),
                ],
            )
        if _empty(c, "products"):
            c.executemany(
                "INSERT INTO products(title,channel,status,note) VALUES(?,?,?,?)",
                [
                    ("Pip & Juni sticker pack", "etsy", "live", "POD."),
                    ("STORYWRITER26 short #41", "youtube", "rendering", "Toon Studio."),
                ],
            )
