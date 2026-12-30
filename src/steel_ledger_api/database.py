import json
from collections.abc import Iterator
from functools import cache
from typing import Annotated, Any

import boto3
from botocore.config import Config
from fastapi import Depends
from sqlalchemy import Engine, MetaData, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session

from steel_ledger_api.settings import Settings


class Base(DeclarativeBase):
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",
        }
    )


def read_login_on_connect(engine: Engine, secret_arn: str) -> None:
    region = secret_arn.split(":")[3]
    limits = Config(
        connect_timeout=3, read_timeout=3, retries={"total_max_attempts": 2}
    )
    secrets = boto3.client("secretsmanager", region_name=region, config=limits)

    @event.listens_for(engine, "do_connect")
    def add_login(_: Any, __: Any, ___: Any, options: dict[str, Any]) -> None:
        login = json.loads(
            secrets.get_secret_value(SecretId=secret_arn)["SecretString"]
        )
        options["user"] = login["username"]
        options["password"] = login["password"]


def build_engine(settings: Settings) -> Engine:
    engine = create_engine(
        settings.database_url,
        connect_args={"connect_timeout": 5, "tcp_user_timeout": 10_000},
        pool_pre_ping=True,
    )
    if settings.database_secret_arn:
        read_login_on_connect(engine, settings.database_secret_arn)
    return engine


@cache
def get_engine() -> Engine:
    return build_engine(Settings())


def get_session() -> Iterator[Session]:
    with Session(get_engine()) as session:
        yield session


DatabaseSession = Annotated[Session, Depends(get_session)]
