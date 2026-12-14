from fastapi import APIRouter, HTTPException
from app.routers.common import rows, one
router = APIRouter()

@router.get("/rooms")
def list_rooms():
    return {"api_version": 1, "resource": "rooms", "rooms": rows("SELECT * FROM rooms ORDER BY n")}

@router.get("/rooms/{room_id}")
def get_room(room_id: str):
    r = one("SELECT * FROM rooms WHERE id=?", (room_id,))
    if not r:
        raise HTTPException(404, "room not found")
    return r
