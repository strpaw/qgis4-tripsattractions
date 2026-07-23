"""add_countries_table

Revision ID: 9c61b7dda04b
Revises: 
Create Date: 2026-07-21 12:00:39.487288

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9c61b7dda04b'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLE_NAME = "countries"

def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "countries",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name_en", sa.String(), nullable=False, unique=True),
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
            'List of countries'
        )
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(f"DELETE FROM gpkg_contents WHERE table_name = '{TABLE_NAME}'")
    op.drop_table(TABLE_NAME)
