from fastapi.testclient import TestClient

from docextract.api import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_gecerli_fatura_200():
    r = client.post("/invoices/validate", json={"vendor": "ABC MMC", "total": 51})
    assert r.status_code == 200
    assert r.json()["currency"] == "AZN"


def test_gecersiz_fatura_422():
    r = client.post(
        "/invoices/validate",
        json={"vendor": "ABC MMC", "total": 10, "currency": "RUB"},
    )
    assert r.status_code == 422
