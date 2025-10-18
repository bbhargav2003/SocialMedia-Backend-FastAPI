"""create posts table

Revision ID: b0d5f21271f7
Revises: 
Create Date: 2025-10-17 12:08:41.314456

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b0d5f21271f7'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

#all logic for creating post table
def upgrade() -> None:
    op.create_table("posts",sa.Column("id",sa.Integer(),nullable=False,primary_key=True),
                    sa.Column("title",sa.String(),nullable=False),
                    sa.Column("content",sa.String(),nullable=False),
                    sa.Column("published",sa.Boolean(),nullable=False,server_default="TRUE"),
                    sa.Column("created_at",sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text("now()")))

#for rolling back..
def downgrade() -> None:
    op.drop_table("posts")

