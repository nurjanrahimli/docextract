from datetime import date
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from docextract.llm import yapili_cikar
from docextract.schemas import Invoice, InvoiceLLM

IYI = '{"vendor": "ABC MMC", "total": 78.2}'
BOZUK = '{"vendor": "ABC MMC", "total": "bozuk"}'


def sahte_llm(*cevaplar):
    sira = iter(cevaplar)

    def sahte_chat(**kwargs):
        return SimpleNamespace(message=SimpleNamespace(content=next(sira)))

    return sahte_chat


def test_gecerli_cevap_invoice_olur(monkeypatch):
    monkeypatch.setattr("docextract.llm.ollama.chat", sahte_llm(IYI))
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.vendor == "ABC MMC"
    assert fatura.currency == "AZN"


def test_onarim_dongusu_ikinci_denemede_duzeltir(monkeypatch):
    monkeypatch.setattr("docextract.llm.ollama.chat", sahte_llm(BOZUK, IYI))
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.total == 78.2


def test_hep_bozuksa_sonunda_vazgecer(monkeypatch):
    monkeypatch.setattr("docextract.llm.ollama.chat", sahte_llm(BOZUK, BOZUK, BOZUK))
    with pytest.raises(ValidationError):
        yapili_cikar("herhangi bir metin", Invoice)


def test_taslak_resmi_forma_gecer(monkeypatch):
    taslak = (
        '{"vendor": "ABC MMC", "total": 78.2, "currency": "AZN",'
        ' "invoice_date": "08.12.2026", "items": []}'
    )
    monkeypatch.setattr("docextract.llm.ollama.chat", sahte_llm(taslak))
    fatura = yapili_cikar("herhangi bir metin", InvoiceLLM, hedef=Invoice)
    assert isinstance(fatura, Invoice)
    assert fatura.invoice_date == date(2026, 12, 8)
