"""invoices tablosunu oluştur

Revision ID: 0001
Revises:
"""
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id SERIAL PRIMARY KEY,
            vendor TEXT NOT NULL,
            total NUMERIC(12,2) NOT NULL CHECK (total > 0),
            currency TEXT NOT NULL DEFAULT 'AZN'
        )
    """)


def downgrade() -> None:
    op.execute("DROP TABLE invoices")
