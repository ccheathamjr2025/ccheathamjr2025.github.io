from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.routers.common import rows, one
from app.db import conn
router = APIRouter()
GATE = {"cj_penthouse", "ceo_avery"}


class AgentIn(BaseModel):
    id: str
    name: str
    role: str = ""
    model: str = "claude"
    wing: str = ""
    requested_by: str = "ceo_avery"


@router.get("/facilities/status")
def status():
    return {"services": rows("SELECT * FROM facilities_status"),
            "agents": rows("SELECT id,name,status,gate FROM agents")}


@router.get("/facilities/diagnose/{agent_id}")
def diagnose(agent_id: str):
    a = one("SELECT * FROM agents WHERE id=?", (agent_id,))
    if not a:
        raise HTTPException(404, "agent not found")
    return {"agent": a, "reachable": True, "gate": bool(a["gate"])}


@router.post("/facilities/add-agent")
def add_agent(a: AgentIn):
    # Facilities creates agents, not rooms. Gated to Cj / Avery.
    if a.requested_by not in GATE:
        raise HTTPException(403, "only cj_penthouse or ceo_avery may add agents")
    if one("SELECT id FROM agents WHERE id=?", (a.id,)):
        raise HTTPException(409, "agent id already exists")
    with conn() as c:
        c.execute(
            "INSERT INTO agents(id,name,model,wing,role,status,gate) VALUES(?,?,?,?,?,'active',0)",
            (a.id, a.name, a.model, a.wing, a.role),
        )
    return {"ok": True, "agent": one("SELECT * FROM agents WHERE id=?", (a.id,))}


@router.post("/facilities/retire-agent/{agent_id}")
def retire_agent(agent_id: str, requested_by: str = "ceo_avery"):
    if requested_by not in GATE:
        raise HTTPException(403, "only cj_penthouse or ceo_avery may retire agents")
    if not one("SELECT id FROM agents WHERE id=?", (agent_id,)):
        raise HTTPException(404, "agent not found")
    with conn() as c:
        c.execute("UPDATE agents SET status='retired' WHERE id=?", (agent_id,))
    return {"ok": True, "id": agent_id, "status": "retired"}
