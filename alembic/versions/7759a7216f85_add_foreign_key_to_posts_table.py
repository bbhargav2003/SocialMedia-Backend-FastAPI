"""add foreign key to posts table

Revision ID: 7759a7216f85
Revises: 89b329552aa8
Create Date: 2025-10-17 15:14:51.458170

"""
from tokenize import String
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7759a7216f85'
down_revision: Union[str, None] = '89b329552aa8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('owner_id',sa.Integer(),nullable=False))
    op.create_foreign_key('posts_users_fk',source_table="posts",referent_table="users",ondelete="CASCADE",local_cols=['owner_id'],remote_cols=['id'])
    pass


def downgrade() -> None:
    op.drop_constraint('posts_users_fk',table_name='posts')
    op.drop_column('posts','owner_id')
    pass
