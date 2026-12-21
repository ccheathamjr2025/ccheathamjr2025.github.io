from fastapi import APIRouter
from pydantic import BaseModel
from app.routers.common import rows, one
from app.db import conn
router = APIRouter()


class CommIn(BaseModel):
    from_agent: str
    to_agent: str
    message: str
    channel: str = "ops"


@router.get("/comms")
def list_comms():
    return {"comms": rows("SELECT * FROM comms ORDER BY id")}


@router.post("/comms")
def send_comm(m: CommIn):
    # Agent-to-agent, inside the compound only.
    with conn() as c:
        cur = c.execute(
            "INSERT INTO comms(from_agent,to_agent,channel,message,created_at) VALUES(?,?,?,?,?)",
            (m.from_agent, m.to_agent, m.channel, m.message, "2026-12-21T00:00:00Z"),
        )
        cid = cur.lastrowid
    return {"ok": True, "comm": one("SELECT * FROM comms WHERE id=?", (cid,))}
