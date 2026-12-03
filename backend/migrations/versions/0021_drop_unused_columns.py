"""Drop columns that application code wrote but never read.

``chat_agent_runs.graph_version`` was always the same literal for every run and
``repository_syncs.version_hint_sequence`` only ever incremented itself, so
neither carried per-row information the code consumed. Dropping them keeps the
durable schema to the fields the code actually reads.
"""

import sqlalchemy as sa
from alembic import op

revision = "0021_drop_unused_columns"
down_revision = "0020_chat_retention"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column("chat_agent_runs", "graph_version")
    op.drop_constraint("version_hint_sequence", "repository_syncs", type_="check")
    op.drop_column("repository_syncs", "version_hint_sequence")


def downgrade():
    op.add_column(
        "chat_agent_runs",
        sa.Column(
            "graph_version",
            sa.String(64),
            nullable=False,
            server_default="chat-graph-v1",
        ),
    )
    op.alter_column("chat_agent_runs", "graph_version", server_default=None)
    op.add_column(
        "repository_syncs",
        sa.Column(
            "version_hint_sequence",
            sa.BigInteger(),
            nullable=False,
            server_default="0",
        ),
    )
    op.create_check_constraint(
        "version_hint_sequence", "repository_syncs", "version_hint_sequence >= 0"
    )
