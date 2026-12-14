from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/desks")
def list_desks():
    return {"desks": rows("SELECT * FROM desks")}
