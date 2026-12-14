from fastapi import APIRouter
from app.routers.common import rows
router = APIRouter()

@router.get("/vault")
def list_vault():
    # Metadata only. No key material is ever stored or returned.
    return {"vault": rows("SELECT id,name,kind,owner_desk,status,note,has_secret FROM vault_items"),
            "policy": "Filesystem vault under OneDrive on Victus is the system of record. No secrets in repo."}
