import logging
import os
import time

import httpx
import ollama
from pydantic import BaseModel, ValidationError

log = logging.getLogger(__name__)

MODEL = os.environ.get("LLM_MODEL", "qwen2.5:3b")
ZAMAN_ASIMI = float(os.environ.get("LLM_TIMEOUT", "120"))
BAGLANTI_DENEME_SAYISI = 3
ONARIM_SAYISI = 2

# Karsilastirma icin: bulut API'si olsaydi 1 milyon token kac dolar tutardi
GIRDI_FIYATI = float(os.environ.get("LLM_GIRDI_FIYATI", "1.0"))
CIKTI_FIYATI = float(os.environ.get("LLM_CIKTI_FIYATI", "5.0"))

SISTEM_MESAJI = (
    "Sen bir doküman bilgi çıkarma asistanısın. "
    "Sadece metinde açıkça yazan bilgileri çıkar. "
    "Metinde olmayan bir alanı uydurma, boş bırak."
)

istemci = ollama.Client(timeout=ZAMAN_ASIMI)


def maliyet_hesapla(girdi_token: int, cikti_token: int) -> float:
    return (
        girdi_token / 1_000_000 * GIRDI_FIYATI
        + cikti_token / 1_000_000 * CIKTI_FIYATI
    )


def llm_cagir(mesajlar: list[dict], sema: type[BaseModel]) -> str:
    bekleme = 1.0
    for deneme in range(1, BAGLANTI_DENEME_SAYISI + 1):
        try:
            cevap = istemci.chat(
                model=MODEL,
                messages=mesajlar,
                format=sema.model_json_schema(),
                options={"temperature": 0},
            )
            girdi = cevap.prompt_eval_count or 0
            cikti = cevap.eval_count or 0
            sure = (cevap.total_duration or 0) / 1_000_000_000
            log.info(
                "LLM cagrisi: model=%s girdi=%d cikti=%d token, sure=%.1f sn, "
                "tahmini maliyet=$%.5f",
                MODEL,
                girdi,
                cikti,
                sure,
                maliyet_hesapla(girdi, cikti),
            )
            return cevap.message.content
        except httpx.TransportError as hata:
            if deneme == BAGLANTI_DENEME_SAYISI:
                raise
            log.warning("LLM'e ulasilamadi (%s). %.1f sn sonra tekrar.", hata, bekleme)
            time.sleep(bekleme)
            bekleme *= 2
    raise AssertionError("buraya ulasilmamali")


def yapili_cikar(
    metin: str, sema: type[BaseModel], hedef: type[BaseModel] | None = None
) -> BaseModel:
    mesajlar = [
        {"role": "system", "content": SISTEM_MESAJI},
        {"role": "user", "content": metin},
    ]
    for deneme in range(1, ONARIM_SAYISI + 2):
        icerik = llm_cagir(mesajlar, sema)
        try:
            sonuc = sema.model_validate_json(icerik)
            if hedef is not None:
                sonuc = hedef.model_validate(sonuc.model_dump())
            return sonuc
        except ValidationError as hata:
            if deneme == ONARIM_SAYISI + 1:
                raise
            log.warning("Deneme %d gecersiz, onarim isteniyor: %s", deneme, hata)
            mesajlar.append({"role": "assistant", "content": icerik})
            mesajlar.append(
                {
                    "role": "user",
                    "content": f"Cevabinda su hatalar var:\n{hata}\n"
                    "Lutfen duzeltilmis JSON'u tekrar yaz.",
                }
            )
    raise AssertionError("buraya ulasilmamali")
