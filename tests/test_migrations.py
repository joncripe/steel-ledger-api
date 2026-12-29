import subprocess
import sys

from alembic import command
from alembic.config import Config


def test_migrations_run_both_ways_and_match_the_models() -> None:
    config = Config("alembic.ini")
    command.downgrade(config, "base")
    command.upgrade(config, "head")
    subprocess.run([sys.executable, "-m", "alembic", "check"], check=True)
