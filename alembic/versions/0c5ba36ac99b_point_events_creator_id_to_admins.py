"""point events creator_id to admins

Revision ID: 0c5ba36ac99b
Revises: 463b4ec316c2
Create Date: 2026-12-18 23:51:36.495702

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0c5ba36ac99b'
down_revision: Union[str, Sequence[str], None] = '463b4ec316c2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
  op.drop_constraint(
      "events_creator_id_fkey", "events", type_="foreignkey"
  )
  op.create_foreign_key(
      "events_creator_id_fkey", "events", "admins", ["creator_id"], ["id"]
  )


def downgrade() -> None:
  op.drop_constraint(
      "events_creator_id_fkey", "events", type_="foreignkey"
  )
  op.create_foreign_key(
      "events_creator_id_fkey", "events", "members", ["creator_id"], ["id"]
  )