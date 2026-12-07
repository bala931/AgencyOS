
"""initial schema

Revision ID: 574d2a5c2e93
Revises:
Create Date: 2026-11-14 11:56:18.473075
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# Revision identifiers
revision: str = "574d2a5c2e93"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create the initial database schema."""

    # Create the PostgreSQL ENUM independently.
    task_status = postgresql.ENUM(
        "TODO",
        "IN_PROGRESS",
        "DONE",
        name="taskstatus",
        create_type=False,
    )

    task_status.create(op.get_bind(), checkfirst=True)

    # Create briefs table.
    op.create_table(
        "briefs",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=1000), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name="briefs_pkey"),
    )

    op.create_index(
        "ix_briefs_id",
        "briefs",
        ["id"],
        unique=False,
    )

    # Create tasks table.
    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=1000), nullable=False),
        sa.Column("status", task_status, nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("brief_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["brief_id"],
            ["briefs.id"],
            name="tasks_brief_id_fkey",
        ),
        sa.PrimaryKeyConstraint("id", name="tasks_pkey"),
    )

    op.create_index(
        "ix_tasks_id",
        "tasks",
        ["id"],
        unique=False,
    )


def downgrade() -> None:
    """Remove the initial database schema."""

    op.drop_index("ix_tasks_id", table_name="tasks")
    op.drop_table("tasks")

    op.drop_index("ix_briefs_id", table_name="briefs")
    op.drop_table("briefs")

    task_status = postgresql.ENUM(
        "TODO",
        "IN_PROGRESS",
        "DONE",
        name="taskstatus",
        create_type=False,
    )

    task_status.drop(op.get_bind(), checkfirst=True)
