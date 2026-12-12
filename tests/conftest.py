import os

os.environ.setdefault(
    "DATABASE_URL", "postgresql://postgres:dev@localhost:5433/docextract_test"
)

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402

from docextract.db import get_connection  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def veritabanini_hazirla():
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture(autouse=True)
def tabloyu_temizle():
    with get_connection() as conn:
        conn.execute("TRUNCATE invoices RESTART IDENTITY")
