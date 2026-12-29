from typing import Literal

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from steel_ledger_api.database import DatabaseSession

router = APIRouter()


class Health(BaseModel):
    status: Literal["ok"]


@router.get("/health")
def read_health(session: DatabaseSession) -> Health:
    try:
        session.execute(text("SELECT 1"))
    except OperationalError as error:
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE, "Database unavailable"
        ) from error
    return Health(status="ok")
