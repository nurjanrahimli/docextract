import os

import ollama
from pydantic import BaseModel

MODEL = os.environ.get("LLM_MODEL", "qwen2.5:3b")

SISTEM_MESAJI = (
    "Sen bir doküman bilgi çıkarma asistanısın. "
    "Sadece metinde açıkça yazan bilgileri çıkar. "
    "Metinde olmayan bir alanı uydurma, boş bırak."
)


def yapili_cikar(metin: str, sema: type[BaseModel]) -> BaseModel:
    cevap = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SISTEM_MESAJI},
            {"role": "user", "content": metin},
        ],
        format=sema.model_json_schema(),
        options={"temperature": 0},
    )
    return sema.model_validate_json(cevap.message.content)
