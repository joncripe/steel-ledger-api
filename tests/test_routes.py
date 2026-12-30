import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from steel_ledger_api.database import get_session
from steel_ledger_api.main import app


@pytest.fixture
def unreachable_database(monkeypatch: pytest.MonkeyPatch) -> None:
    engine = create_engine("postgresql+psycopg://127.0.0.1:1/none?connect_timeout=1")
    monkeypatch.setitem(app.dependency_overrides, get_session, lambda: Session(engine))


def test_hello_there_needs_the_database(client: TestClient) -> None:
    response = client.get("/hello-there")

    assert response.status_code == 200
    assert response.text == "General Kenobi"


@pytest.mark.usefixtures("unreachable_database")
def test_only_health_works_without_the_database(client: TestClient) -> None:
    hello = client.get("/hello-there")

    assert hello.status_code == 500
    assert hello.text == "Internal Server Error"
    assert client.get("/health").json() == {"status": "ok"}
