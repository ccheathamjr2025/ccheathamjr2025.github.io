"""CJCC WORLD — FastAPI backend (reference build).

Port 8000. SQLite. No Streamlit. Mounts the documented routers:
agents, tasks, mail, decisions, vault, toolbox, comms, signals, desks,
facilities — plus rooms and offices.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import init_db, seed
from app.routers import (
    agents, comms, decisions, desks, facilities, mail, offices, rooms,
    signals, tasks, toolbox, vault,
)

app = FastAPI(title="CJCC WORLD", version="ref-1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # reference/dev only
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    init_db()
    seed()


@app.get("/api/health")
def health():
    return {"ok": True, "service": "cjcc-world", "stack": ["fastapi", "sqlite"], "streamlit": False}


for r in (rooms, offices, agents, desks, tasks, mail, comms, decisions,
          vault, toolbox, signals, facilities):
    app.include_router(r.router, prefix="/api")
