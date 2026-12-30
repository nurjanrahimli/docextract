"""create invoices"""

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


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
