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
