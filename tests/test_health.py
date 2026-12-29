import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from steel_ledger_api.database import get_session
from steel_ledger_api.main import app


def test_health_reaches_the_database(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_reports_an_unreachable_database(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    engine = create_engine("postgresql+psycopg://127.0.0.1:1/none?connect_timeout=1")
    monkeypatch.setitem(app.dependency_overrides, get_session, lambda: Session(engine))

    assert client.get("/health").status_code == 503
