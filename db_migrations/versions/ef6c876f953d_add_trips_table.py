"""add_trips_table

Revision ID: ef6c876f953d
Revises: 9c61b7dda04b
Create Date: 2026-07-21 12:03:16.013744

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef6c876f953d'
down_revision: Union[str, Sequence[str], None] = '9c61b7dda04b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLE_NAME: str = 'trips'

def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        TABLE_NAME,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name_en", sa.String(), nullable=False),
        sa.Column("name_pl", sa.String(), nullable=False),
        sa.Column("start_date", sa.Date, nullable=False),
        sa.Column("end_date", sa.Date, nullable=False),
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
            'List of trips'
        )
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(f"DELETE FROM gpkg_contents WHERE table_name = '{TABLE_NAME}'")
    op.drop_table(TABLE_NAME)
