from collections.abc import Iterator

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, make_url, text

from steel_ledger_api.database import get_engine
from steel_ledger_api.main import app
from steel_ledger_api.settings import Settings


@pytest.fixture(scope="session", autouse=True)
def test_database() -> Iterator[None]:
    url = make_url(Settings().database_url)
    test_url = url.set(database="steel_ledger_test")
    server = create_engine(url, isolation_level="AUTOCOMMIT")
    with server.connect() as connection:
        connection.execute(text("DROP DATABASE IF EXISTS steel_ledger_test"))
        connection.execute(text("CREATE DATABASE steel_ledger_test"))
    server.dispose()
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("DATABASE_URL", test_url.render_as_string(hide_password=False))
        command.upgrade(Config("alembic.ini"), "head")
        yield
    get_engine().dispose()


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app, raise_server_exceptions=False) as test_client:
        yield test_client
