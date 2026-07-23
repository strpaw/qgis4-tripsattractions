"""add_transport_type

Revision ID: 615c1b292bdf
Revises: ef6c876f953d
Create Date: 2026-07-21 13:45:41.811883

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '615c1b292bdf'
down_revision: Union[str, Sequence[str], None] = 'ef6c876f953d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLE_NAME: str = 'transport_types'


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        TABLE_NAME,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name_en", sa.String()),
        sa.Column("name_pl", sa.String()),
    )

    op.execute(f"""
        INSERT INTO gpkg_contents (
            table_name,
            data_type,
            identifier,
            description
        )
        VALUES (
            '{TABLE_NAME}',
            'attributes',
            '{TABLE_NAME}',
            'List of transport types'
        )
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(f"DELETE FROM gpkg_contents WHERE table_name = '{TABLE_NAME}'")
    op.drop_table(TABLE_NAME)
