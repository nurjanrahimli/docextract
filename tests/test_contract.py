from datetime import date

import pytest
from pydantic import ValidationError

from docextract.schemas import Contract

TARAFLAR = ["Xəzər Logistika ASC", "Kod Studiya MMC"]


def test_gecerli_sozlesme():
    s = Contract(
        parties=TARAFLAR,
        start_date="01.12.2026",
        end_date="31.05.2027",
        total_value=24000,
        termination_notice_days=30,
    )
    assert s.start_date == date(2026, 12, 1)
    assert s.end_date == date(2027, 5, 31)
    assert s.currency == "AZN"


def test_tek_taraf_reddedilir():
    with pytest.raises(ValidationError):
        Contract(parties=["Kod Studiya MMC"])


def test_bitis_baslangictan_once_reddedilir():
    with pytest.raises(ValidationError):
        Contract(parties=TARAFLAR, start_date="31.05.2027", end_date="01.12.2026")


def test_eksi_fesih_suresi_reddedilir():
    with pytest.raises(ValidationError):
        Contract(parties=TARAFLAR, termination_notice_days=-5)
