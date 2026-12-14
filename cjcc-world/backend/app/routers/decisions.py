from fastapi import APIRouter, HTTPException
from app.routers.common import rows, one
from app.db import conn
router = APIRouter()

@router.get("/decisions")
def list_decisions():
    return {"decisions": rows("SELECT * FROM decisions ORDER BY id")}

@router.post("/decisions/{did}/confirm")
def confirm(did: str):
    # Local reference action only. Real confirmation authority is Cj.
    if not one("SELECT id FROM decisions WHERE id=?", (did,)):
        raise HTTPException(404, "decision not found")
    with conn() as c:
        c.execute("UPDATE decisions SET status='CONFIRMED (local ref)' WHERE id=?", (did,))
    return {"id": did, "status": "CONFIRMED (local ref)", "note": "Reference only; canonical confirm is Cj on Victus."}
