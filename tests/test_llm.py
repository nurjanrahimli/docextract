from datetime import date
from types import SimpleNamespace

import httpx
import pytest
from pydantic import ValidationError

from docextract.llm import yapili_cikar
from docextract.schemas import Invoice, InvoiceLLM

IYI = '{"vendor": "ABC MMC", "total": 78.2}'
BOZUK = '{"vendor": "ABC MMC", "total": "bozuk"}'
KOPUK = httpx.ConnectError("baglanti yok")


def sahte_llm(*cevaplar):
    sira = iter(cevaplar)

    def sahte_chat(**kwargs):
        cevap = next(sira)
        if isinstance(cevap, Exception):
            raise cevap
        return SimpleNamespace(message=SimpleNamespace(content=cevap))

    return sahte_chat


@pytest.fixture(autouse=True)
def beklemeyi_kapat(monkeypatch):
    monkeypatch.setattr("docextract.llm.time.sleep", lambda saniye: None)


def test_gecerli_cevap_invoice_olur(monkeypatch):
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(IYI))
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.vendor == "ABC MMC"
    assert fatura.currency == "AZN"


def test_onarim_dongusu_ikinci_denemede_duzeltir(monkeypatch):
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(BOZUK, IYI))
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.total == 78.2


def test_hep_bozuksa_sonunda_vazgecer(monkeypatch):
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(BOZUK, BOZUK, BOZUK))
    with pytest.raises(ValidationError):
        yapili_cikar("herhangi bir metin", Invoice)


def test_taslak_resmi_forma_gecer(monkeypatch):
    taslak = (
        '{"vendor": "ABC MMC", "total": 78.2, "currency": "AZN",'
        ' "invoice_date": "08.12.2026", "items": []}'
    )
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(taslak))
    fatura = yapili_cikar("herhangi bir metin", InvoiceLLM, hedef=Invoice)
    assert isinstance(fatura, Invoice)
    assert fatura.invoice_date == date(2026, 12, 8)


def test_baglanti_kopunca_tekrar_dener(monkeypatch):
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(KOPUK, KOPUK, IYI))
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.vendor == "ABC MMC"


def test_baglanti_hic_gelmezse_vazgecer(monkeypatch):
    monkeypatch.setattr("docextract.llm.istemci.chat", sahte_llm(KOPUK, KOPUK, KOPUK))
    with pytest.raises(httpx.ConnectError):
        yapili_cikar("herhangi bir metin", Invoice)
