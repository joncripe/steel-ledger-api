import logging
from importlib import import_module
from pkgutil import walk_packages

from alembic import context

from steel_ledger_api import features
from steel_ledger_api.database import Base, get_engine

logging.basicConfig(level=logging.INFO, format="%(message)s")

for module in walk_packages(features.__path__, f"{features.__name__}."):
    import_module(module.name)

with get_engine().connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
