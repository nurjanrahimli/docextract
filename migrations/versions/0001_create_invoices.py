"""create invoices

Revision ID: 0001
Revises:
Create Date: 2026-12-12

"""
from typing import Sequence, Union

from alembic import op

revision: str = "0001"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE invoices (
            id           SERIAL PRIMARY KEY,
            vendor       TEXT NOT NULL,
            total        NUMERIC(12, 2) NOT NULL,
            currency     TEXT NOT NULL DEFAULT 'AZN',
            invoice_date DATE,
            created_at   TIMESTAMPTZ NOT NULL DEFAULT now()
        )
    """)


def downgrade() -> None:
    op.execute("DROP TABLE invoices")
