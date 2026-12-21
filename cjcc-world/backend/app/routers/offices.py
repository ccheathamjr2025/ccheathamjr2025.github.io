"""Offices aggregator — the per-wing payload that proves data loads end to end.

Each office (desk) returns its rooms, agents, tasks, and its domain dataset in
one call, so the frontend can render a wing straight from one request.
"""
from fastapi import APIRouter, HTTPException
from app.routers.common import rows, one

router = APIRouter()

# desk -> (table, label) for the office's domain dataset
DOMAIN = {
    "executive": ("decisions", "decisions"),
    "operations": ("facilities_status", "services"),
    "markets": ("signals", "signals"),
    "comms": ("comms", "comms"),
    "governance": ("vault_items", "vault"),
    "commerce": ("deals", "deals"),
    "benefits": ("claims", "claims"),
    "concierge": ("jobs", "jobs"),
    "creative": ("products", "products"),
    "penthouse": ("tasks", "tasks"),
}


@router.get("/offices")
def list_offices():
    out = []
    for d in rows("SELECT * FROM desks"):
        rc = one("SELECT COUNT(*) AS n FROM rooms WHERE desk=?", (d["id"],))["n"]
        tc = one("SELECT COUNT(*) AS n FROM tasks WHERE desk=?", (d["id"],))["n"]
        out.append({**d, "rooms": rc, "open_tasks": tc})
    return {"offices": out}


@router.get("/offices/{desk}")
def office(desk: str):
    d = one("SELECT * FROM desks WHERE id=?", (desk,))
    if not d:
        raise HTTPException(404, "office not found")
    payload = {
        "desk": d,
        "rooms": rows("SELECT * FROM rooms WHERE desk=? ORDER BY n", (desk,)),
        "agents": rows("SELECT * FROM agents WHERE lower(wing)=lower(?) OR id=?",
                       (d["wing"], d["lead_agent"] or "")),
        "tasks": rows("SELECT * FROM tasks WHERE desk=? ORDER BY id", (desk,)),
    }
    table, label = DOMAIN.get(desk, (None, None))
    if table:
        payload[label] = rows(f"SELECT * FROM {table}"
                              + (" WHERE desk=?" if table == "tasks" else ""),
                              (desk,) if table == "tasks" else ())
    if desk == "penthouse":
        payload["overview"] = _overview()
    return payload


def _count(sql, params=()):
    return one(sql, params)["n"]


def _overview():
    return {
        "rooms": _count("SELECT COUNT(*) n FROM rooms"),
        "agents_active": _count("SELECT COUNT(*) n FROM agents WHERE status='active'"),
        "desks": _count("SELECT COUNT(*) n FROM desks"),
        "open_tasks": _count("SELECT COUNT(*) n FROM tasks WHERE status='open'"),
        "decisions_pending": _count("SELECT COUNT(*) n FROM decisions WHERE status LIKE 'PENDING%'"),
        "signals_staged": _count("SELECT COUNT(*) n FROM signals WHERE staged=1 AND fired=0"),
        "deals": _count("SELECT COUNT(*) n FROM deals"),
        "claims": _count("SELECT COUNT(*) n FROM claims"),
        "jobs": _count("SELECT COUNT(*) n FROM jobs"),
        "products": _count("SELECT COUNT(*) n FROM products"),
        "mail_unread": _count("SELECT COUNT(*) n FROM mail WHERE unread=1"),
        "services": rows("SELECT * FROM facilities_status"),
    }


@router.get("/overview")
def overview():
    return _overview()
