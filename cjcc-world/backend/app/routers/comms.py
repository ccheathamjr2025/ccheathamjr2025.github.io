from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/comms")
def list_comms():
    return {"comms": rows("SELECT * FROM comms ORDER BY id")}
