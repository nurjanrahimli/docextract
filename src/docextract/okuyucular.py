import unicodedata
from pathlib import Path

import pdfplumber


class DesteklenmeyenFormat(Exception):
    """Okuyamadigimiz bir dosya uzantisi geldi."""


class BosDokuman(Exception):
    """Dosyadan hic metin cikmadi (ornegin taranmis PDF)."""


def pdf_oku(yol: Path) -> str:
    with pdfplumber.open(yol) as pdf:
        sayfalar = [sayfa.extract_text() or "" for sayfa in pdf.pages]
    return "\n".join(sayfalar)


OKUYUCULAR = {".pdf": pdf_oku}


def dokuman_oku(yol: Path) -> str:
    okuyucu = OKUYUCULAR.get(yol.suffix.lower())
    if okuyucu is None:
        raise DesteklenmeyenFormat(yol.suffix)
    metin = unicodedata.normalize("NFC", okuyucu(yol)).strip()
    if not metin:
        raise BosDokuman(yol.name)
    return metin
