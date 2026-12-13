import logging
import os

import ollama
from pydantic import BaseModel, ValidationError

log = logging.getLogger(__name__)

MODEL = os.environ.get("LLM_MODEL", "qwen2.5:3b")
ONARIM_SAYISI = 2

SISTEM_MESAJI = (
    "Sen bir doküman bilgi çıkarma asistanısın. "
    "Sadece metinde açıkça yazan bilgileri çıkar. "
    "Metinde olmayan bir alanı uydurma, boş bırak."
)


def yapili_cikar(
    metin: str, sema: type[BaseModel], hedef: type[BaseModel] | None = None
) -> BaseModel:
    mesajlar = [
        {"role": "system", "content": SISTEM_MESAJI},
        {"role": "user", "content": metin},
    ]
    for deneme in range(1, ONARIM_SAYISI + 2):
        cevap = ollama.chat(
            model=MODEL,
            messages=mesajlar,
            format=sema.model_json_schema(),
            options={"temperature": 0},
        )
        icerik = cevap.message.content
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
