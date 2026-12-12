from fastapi.testclient import TestClient

from docextract.api import app

client = TestClient(app)


def test_kaydet_ve_getir():
    r = client.post("/invoices", json={"vendor": "ABC MMC", "total": 51.5})
    assert r.status_code == 201
    yeni_id = r.json()["id"]

    r2 = client.get(f"/invoices/{yeni_id}")
    assert r2.status_code == 200
    assert r2.json()["vendor"] == "ABC MMC"
    assert r2.json()["currency"] == "AZN"


def test_olmayan_fatura_404():
    r = client.get("/invoices/999")
    assert r.status_code == 404
