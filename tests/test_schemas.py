from datetime import date

import pytest
from pydantic import ValidationError

from docextract.schemas import Invoice, LineItem


def test_gecerli_fatura():
    f = Invoice(
        vendor="ABC MMC",
        total=51.0,
        items=[{"name": "Defter", "quantity": 2, "unit_price": 25.5}],
    )
    assert f.currency == "AZN"
    assert f.items[0].name == "Defter"


def test_eksi_adet_reddedilir():
    with pytest.raises(ValidationError):
        LineItem(name="Defter", quantity=-1, unit_price=10)


def test_gecersiz_para_birimi_reddedilir():
    with pytest.raises(ValidationError):
        Invoice(vendor="X", total=10, currency="RUB")


def test_metin_sayiya_donusur():
    f = Invoice(vendor="X", total="2350.49")
    assert f.total == 2350.49


def test_noktali_tarih_cevrilir():
    f = Invoice(vendor="X", total=1, invoice_date="08.12.2026")
    assert f.invoice_date == date(2026, 12, 8)


def test_sacma_tarih_reddedilir():
    with pytest.raises(ValidationError):
        Invoice(vendor="X", total=1, invoice_date="0812-12-20")
