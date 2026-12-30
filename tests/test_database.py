import json
from unittest.mock import Mock

import boto3
import pytest
from sqlalchemy import make_url, text
from sqlalchemy.exc import OperationalError

from steel_ledger_api.database import build_engine
from steel_ledger_api.settings import Settings


def test_each_connection_reads_the_current_password(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    url = make_url(Settings().database_url)
    secrets = Mock()
    secrets.get_secret_value.side_effect = [
        {"SecretString": json.dumps({"username": url.username, "password": password})}
        for password in ("before-rotation", url.password)
    ]
    monkeypatch.setattr(boto3, "client", Mock(return_value=secrets))
    engine = build_engine(
        Settings(
            database_url=str(url._replace(username=None, password=None)),
            database_secret_arn="arn:aws:secretsmanager:us-east-1:0:secret:test",
        )
    )

    with pytest.raises(OperationalError), engine.connect():
        pass
    with engine.connect() as connection:
        assert connection.scalar(text("SELECT 1")) == 1
    engine.dispose()
