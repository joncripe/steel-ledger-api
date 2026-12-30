from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from sqlalchemy import text

from steel_ledger_api.database import DatabaseSession

router = APIRouter()


@router.get("/hello-there", response_class=PlainTextResponse)
def answer_hello_there(session: DatabaseSession) -> str:
    session.execute(text("SELECT 1"))
    return "General Kenobi"
