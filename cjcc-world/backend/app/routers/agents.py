from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/agents")
def list_agents():
    return {"agents": rows("SELECT * FROM agents ORDER BY gate DESC, name")}
