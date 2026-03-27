from fastapi import APIRouter
from sqlalchemy import text
from backend.db import engine

router = APIRouter()

@router.get("/stats")
def stats():
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT command FROM events")).fetchall()

    cmds = [r[0] for r in rows]

    return {
        "total": len(cmds),
        "red": sum("red" in c for c in cmds),
        "blue": sum("blue" in c for c in cmds),
        "green": sum("green" in c for c in cmds)
    }