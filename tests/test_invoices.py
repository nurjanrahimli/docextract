from fastapi.testclient import TestClient

from docextract.api import app

client = TestClient(app)


def test_kaydet_ve_getir():
    r = client.post("/invoices", json={"vendor": "ABC MMC", "total": 10})
    assert r.status_code == 201
    yeni_id = r.json()["id"]

    r2 = client.get(f"/invoices/{yeni_id}")
    assert r2.status_code == 200
    assert r2.json()["vendor"] == "ABC MMC"


def test_olmayan_fatura_404():
    r = client.get("/invoices/9999")
    assert r.status_code == 404


def test_para_birimi_filtresi():
    client.post("/invoices", json={"vendor": "Bakı MMC", "total": 10, "currency": "AZN"})
    client.post("/invoices", json={"vendor": "İstanbul AŞ", "total": 20, "currency": "TL"})

    r = client.get("/invoices?currency=TL")
    assert r.status_code == 200
    sonuc = r.json()
    assert len(sonuc) >= 1
    for f in sonuc:
        assert f["currency"] == "TL"


def test_tarih_kaydedilir():
    r = client.post("/invoices", json={"vendor": "ABC MMC", "total": 10, "invoice_date": "2026-12-05"})
    yeni_id = r.json()["id"]

    r2 = client.get(f"/invoices/{yeni_id}")
    assert r2.json()["invoice_date"] == "2026-12-05"
