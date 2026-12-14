from fastapi import APIRouter, HTTPException
from app.routers.common import rows, one
router = APIRouter()

@router.get("/signals")
def list_signals():
    return {"signals": rows("SELECT * FROM signals ORDER BY id")}

@router.post("/signals/{sid}/fire")
def fire(sid: int):
    s = one("SELECT * FROM signals WHERE id=?", (sid,))
    if not s:
        raise HTTPException(404, "signal not found")
    # HARD LIMIT: never submits a broker order. Staged for a human tap only.
    return {
        "id": sid, "submitted": False, "state": "staged",
        "reason": "No broker wired and no unattended auto-submit. One-tap FIRE is Cj only, on Victus.",
    }
