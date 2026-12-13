from pathlib import Path

import docx
import pytest

from docextract.okuyucular import BosDokuman, DesteklenmeyenFormat, dokuman_oku

ORNEKLER = Path(__file__).parent.parent / "samples"


@pytest.mark.parametrize(
    "dosya, beklenenler",
    [
        ("fatura_1.pdf", ["Bakı Ofis Təchizat MMC", "78,20"]),
        ("muqavile_1.docx", ["Kod Studiya", "24 000 AZN", "30 gün"]),
        ("tarif_1.xlsx", ["Tariflər 2027", "Anbar saxlama", "18.5"]),
        ("musteri_1.eml", ["Leyla Məmmədova", "2026/1187", "11,90"]),
    ],
)
def test_her_format_okunur(dosya, beklenenler):
    metin = dokuman_oku(ORNEKLER / dosya)
    for beklenen in beklenenler:
        assert beklenen in metin


def test_buyuk_harfli_uzanti(tmp_path):
    kopya = tmp_path / "FATURA.PDF"
    kopya.write_bytes((ORNEKLER / "fatura_1.pdf").read_bytes())
    assert "78,20" in dokuman_oku(kopya)


def test_desteklenmeyen_format(tmp_path):
    dosya = tmp_path / "tablo.csv"
    dosya.write_text("a,b")
    with pytest.raises(DesteklenmeyenFormat):
        dokuman_oku(dosya)


def test_bos_dokuman(tmp_path):
    bos = tmp_path / "bos.docx"
    docx.Document().save(bos)
    with pytest.raises(BosDokuman):
        dokuman_oku(bos)
