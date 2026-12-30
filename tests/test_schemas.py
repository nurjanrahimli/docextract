import pytest
from pydantic import ValidationError

from docextract.schemas import Invoice


def test_metin_sayiya_cevrilir():
    f = Invoice(vendor="ABC MMC", total="78.20")
    assert f.total == 78.2
    assert f.currency == "AZN"


def test_kelime_reddedilir():
    with pytest.raises(ValidationError):
        Invoice(vendor="ABC MMC", total="yetmiş")


def test_bilinmeyen_para_birimi_reddedilir():
    with pytest.raises(ValidationError):
        Invoice(vendor="ABC MMC", total=10, currency="RUB")


def test_tarih_ve_satirlar():
    f = Invoice(
        vendor="ABC MMC",
        total=51,
        invoice_date="2026-12-08",
        items=[{"name": "Defter", "quantity": 2, "unit_price": 25.5}],
    )
    assert f.invoice_date.year == 2026
    assert f.items[0].name == "Defter"


def test_sifir_adet_reddedilir():
    with pytest.raises(ValidationError):
        Invoice(
            vendor="ABC MMC",
            total=0,
            items=[{"name": "Defter", "quantity": 0, "unit_price": 25.5}],
        )
