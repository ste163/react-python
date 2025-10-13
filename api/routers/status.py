from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlmodel import Session

from database import get_session

router = APIRouter(prefix="/status", tags=["status"])


@router.get("/")
def get_status(db: Annotated[Session, Depends(get_session)]):
    """Health status check"""
    try:
        db.exec(text("SELECT 1"))
        return {"status": "ok"}
    except Exception:
        return {"status": "error"}
