from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/tasks")
def list_tasks(desk: str | None = None):
    if desk:
        return {"tasks": rows("SELECT * FROM tasks WHERE desk=? ORDER BY id", (desk,))}
    return {"tasks": rows("SELECT * FROM tasks ORDER BY id")}
