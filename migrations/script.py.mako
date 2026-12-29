<%
    def without_comments(body):
        return "\n".join(line for line in body.splitlines() if "# ###" not in line)
%>\
import sqlalchemy as sa
from alembic import op
${imports if imports else ""}

revision: str = ${repr(up_revision)}
down_revision: str | None = ${repr(down_revision)}


def upgrade() -> None:
    ${without_comments(upgrades or "pass")}


def downgrade() -> None:
    ${without_comments(downgrades or "pass")}
