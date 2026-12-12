import os

import psycopg

DB_URL = os.environ.get(
    "DATABASE_URL", "postgresql://postgres:dev@localhost:5433/postgres"
)


def get_connection() -> psycopg.Connection:
    return psycopg.connect(DB_URL)
