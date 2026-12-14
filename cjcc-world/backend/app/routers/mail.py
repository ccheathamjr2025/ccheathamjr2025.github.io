from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/mail")
def list_mail(box: str | None = None):
    if box:
        return {"mail": rows("SELECT * FROM mail WHERE box=? ORDER BY id DESC", (box,))}
    return {"mail": rows("SELECT * FROM mail ORDER BY id DESC")}
