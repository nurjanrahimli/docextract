"""invoices tablosuna invoice_date ekle

Revision ID: 0002
Revises: 0001
"""
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE invoices ADD COLUMN invoice_date DATE")


def downgrade() -> None:
    op.execute("ALTER TABLE invoices DROP COLUMN invoice_date")
