import email
import unicodedata
from email import policy
from pathlib import Path

import docx
import openpyxl
import pdfplumber


class DesteklenmeyenFormat(Exception):
    """Okuyamadigimiz bir dosya uzantisi geldi."""


class BosDokuman(Exception):
    """Dosyadan hic metin cikmadi (ornegin taranmis PDF)."""


def pdf_oku(yol: Path) -> str:
    with pdfplumber.open(yol) as pdf:
        sayfalar = [sayfa.extract_text() or "" for sayfa in pdf.pages]
    return "\n".join(sayfalar)


def docx_oku(yol: Path) -> str:
    belge = docx.Document(str(yol))
    satirlar = [paragraf.text for paragraf in belge.paragraphs]
    for tablo in belge.tables:
        for satir in tablo.rows:
            hucreler = [hucre.text for hucre in satir.cells]
            satirlar.append(" | ".join(hucreler))
    return "\n".join(satirlar)


def xlsx_oku(yol: Path) -> str:
    kitap = openpyxl.load_workbook(yol, data_only=True)
    satirlar = []
    for sayfa in kitap.worksheets:
        satirlar.append(f"# {sayfa.title}")
        for satir in sayfa.iter_rows(values_only=True):
            hucreler = ["" if hucre is None else str(hucre) for hucre in satir]
            satirlar.append(" | ".join(hucreler))
    return "\n".join(satirlar)


def eml_oku(yol: Path) -> str:
    mesaj = email.message_from_bytes(yol.read_bytes(), policy=policy.default)
    govde = mesaj.get_body(preferencelist=("plain", "html"))
    icerik = govde.get_content() if govde is not None else ""
    basliklar = [
        f"Kimden: {mesaj['From']}",
        f"Kime: {mesaj['To']}",
        f"Konu: {mesaj['Subject']}",
        f"Tarih: {mesaj['Date']}",
    ]
    return "\n".join(basliklar) + "\n\n" + icerik


OKUYUCULAR = {
    ".pdf": pdf_oku,
    ".docx": docx_oku,
    ".xlsx": xlsx_oku,
    ".eml": eml_oku,
}


def dokuman_oku(yol: Path) -> str:
    okuyucu = OKUYUCULAR.get(yol.suffix.lower())
    if okuyucu is None:
        raise DesteklenmeyenFormat(yol.suffix)
    metin = unicodedata.normalize("NFC", okuyucu(yol)).strip()
    if not metin:
        raise BosDokuman(yol.name)
    return metin
