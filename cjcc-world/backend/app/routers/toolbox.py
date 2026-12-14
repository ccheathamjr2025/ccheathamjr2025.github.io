from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/toolbox")
def list_tools():
    t = rows("SELECT * FROM tools ORDER BY kind, name")
    return {"plugins": [x for x in t if x["kind"] == "plugin"],
            "extensions": [x for x in t if x["kind"] == "extension"],
            "all": t}
