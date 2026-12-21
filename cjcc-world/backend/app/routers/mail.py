from fastapi import APIRouter
from pydantic import BaseModel
from app.routers.common import rows, one
from app.db import conn
router = APIRouter()


class MailIn(BaseModel):
    sender: str
    recipient: str
    subject: str = ""
    body: str = ""
    box: str = "outbox"


@router.get("/mail")
def list_mail(box: str | None = None):
    if box:
        return {"mail": rows("SELECT * FROM mail WHERE box=? ORDER BY id DESC", (box,))}
    return {"mail": rows("SELECT * FROM mail ORDER BY id DESC")}


@router.post("/mail")
def send_mail(m: MailIn):
    # Internal to the compound only. No external mail is ever sent from here.
    with conn() as c:
        cur = c.execute(
            "INSERT INTO mail(box,sender,recipient,subject,body,unread,created_at) "
            "VALUES(?,?,?,?,?,0,?)",
            (m.box, m.sender, m.recipient, m.subject, m.body, "2026-12-21T00:00:00Z"),
        )
        mid = cur.lastrowid
    return {"ok": True, "mail": one("SELECT * FROM mail WHERE id=?", (mid,)),
            "note": "Compound-internal only; nothing left the project."}
