"""create users table

Revision ID: 89b329552aa8
Revises: c61b972824c0
Create Date: 2025-10-17 13:10:55.854209

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '89b329552aa8'
down_revision: Union[str, None] = 'b0d5f21271f7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("users",sa.Column("id",sa.Integer(),nullable=False,primary_key=True),
                    sa.Column("email",sa.String(),nullable=False,unique=True),
                    sa.Column("password",sa.String(),nullable=False),
                    sa.Column("created_at",sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text("now()")))


def downgrade() -> None:
    op.drop_table("users")

