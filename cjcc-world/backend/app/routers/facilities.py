from fastapi import APIRouter, HTTPException
from app.routers.common import rows, one
router = APIRouter()
GATE = {"cj_penthouse", "ceo_avery"}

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
