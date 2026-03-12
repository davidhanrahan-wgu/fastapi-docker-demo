"""create docker_tips table

Revision ID: 001
Revises:
Create Date: 2026-03-12

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "docker_tips",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
    )
    op.create_index(op.f("ix_docker_tips_id"), "docker_tips", ["id"])


def downgrade() -> None:
    op.drop_index(op.f("ix_docker_tips_id"), table_name="docker_tips")
    op.drop_table("docker_tips")
