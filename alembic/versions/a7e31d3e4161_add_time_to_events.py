"""add time to events

Revision ID: a7e31d3e4161
Revises: 0c5ba36ac99b
Create Date: 2026-12-19 00:48:30.256631

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a7e31d3e4161'
down_revision: Union[str, Sequence[str], None] = '0c5ba36ac99b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


"""point events creator_id to admins

Revision ID: 0c5ba36ac99b
Revises: 463b4ec316c2
Create Date: 2026-12-18 23:51:36.495702

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a7e31d3e4161'
down_revision: Union[str, Sequence[str], None] = '0c5ba36ac99b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "events",
        sa.Column("time", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade() -> None:
    op.drop_column("events", "time")