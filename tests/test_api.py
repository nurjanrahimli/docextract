from fastapi.testclient import TestClient

from docextract.api import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_yanlis_toplam_422():
    fatura = {"vendor": "ABC MMC", "total": "30,00",
              "items": [{"description": "Kalem", "quantity": 3, "unit_price": 2.5}]}
    r = client.post("/invoices/validate", json=fatura)
    assert r.status_code == 422


def test_dogru_fatura_200():
    fatura = {"vendor": "ABC MMC", "total": "7,50",
              "items": [{"description": "Kalem", "quantity": 3, "unit_price": 2.5}]}
    r = client.post("/invoices/validate", json=fatura)
    assert r.status_code == 200
