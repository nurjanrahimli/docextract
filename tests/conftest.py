import os

os.environ["DATABASE_URL"] = "postgresql://postgres:dev@localhost:5433/docextract_test"

import pytest
from alembic import command
from alembic.config import Config

from docextract.db import get_connection


@pytest.fixture(scope="session", autouse=True)
def veritabanini_hazirla():
    # Testler başlamadan BİR KEZ: test veritabanını defterin son sayfasına getir
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture(autouse=True)
def temiz_tablo():
    # HER testten önce: tezgâhı sil
    with get_connection() as conn:
        conn.execute("TRUNCATE invoices RESTART IDENTITY")
    yield
