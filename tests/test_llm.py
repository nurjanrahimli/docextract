from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from docextract.llm import yapili_cikar
from docextract.schemas import Invoice


def sahte_llm(json_metni):
    def sahte_chat(**kwargs):
        return SimpleNamespace(message=SimpleNamespace(content=json_metni))

    return sahte_chat


def test_gecerli_cevap_invoice_olur(monkeypatch):
    monkeypatch.setattr(
        "docextract.llm.ollama.chat",
        sahte_llm('{"vendor": "ABC MMC", "total": 78.2}'),
    )
    fatura = yapili_cikar("herhangi bir metin", Invoice)
    assert fatura.vendor == "ABC MMC"
    assert fatura.currency == "AZN"


def test_gecersiz_cevap_reddedilir(monkeypatch):
    monkeypatch.setattr(
        "docextract.llm.ollama.chat",
        sahte_llm('{"vendor": "ABC MMC", "total": "bozuk"}'),
    )
    with pytest.raises(ValidationError):
        yapili_cikar("herhangi bir metin", Invoice)
