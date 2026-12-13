from pathlib import Path

import pytest

from docextract.okuyucular import DesteklenmeyenFormat, dokuman_oku

ORNEKLER = Path(__file__).parent.parent / "samples"


def test_pdf_okunur():
    metin = dokuman_oku(ORNEKLER / "fatura_1.pdf")
    assert "Bakı Ofis Təchizat MMC" in metin
    assert "78,20" in metin


def test_desteklenmeyen_format(tmp_path):
    dosya = tmp_path / "tablo.csv"
    dosya.write_text("a,b")
    with pytest.raises(DesteklenmeyenFormat):
        dokuman_oku(dosya)


def test_docx_okunur():
    metin = dokuman_oku(ORNEKLER / "muqavile_1.docx")
    assert "Kod Studiya" in metin
    assert "24 000 AZN" in metin
    assert "30 gün" in metin


def test_xlsx_okunur():
    metin = dokuman_oku(ORNEKLER / "tarif_1.xlsx")
    assert "Tariflər 2027" in metin
    assert "Anbar saxlama" in metin
    assert "18.5" in metin
