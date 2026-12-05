from datetime import date
from typing import Literal

import pdfplumber
from ollama import chat
from pydantic import ValidationError

from docextract.schemas import Invoice


class InvoiceLLM(Invoice):
    invoice_date: date | None
    currency: Literal["AZN", "TL", "USD"]


MAX_ONARIM = 2

# 1) PDF -> metin
with pdfplumber.open("samples/fatura_1.pdf") as pdf:
    metin = pdf.pages[0].extract_text()

# 2) metin -> LLM -> doğrulama (+ onarım)
mesajlar = [
    {"role": "system", "content": "Fatura metninden bilgileri çıkar. Tarihi YYYY-MM-DD biçiminde yaz. Ondalık ayırıcı olarak nokta kullan. Yalnızca metinde yazanı kullan."},
    {"role": "user", "content": metin},
]

for deneme in range(MAX_ONARIM + 1):
    cevap = chat(model="qwen2.5:3b", messages=mesajlar, format=InvoiceLLM.model_json_schema(), options={"temperature": 0})
    ham = cevap.message.content
    try:
        fatura = InvoiceLLM.model_validate_json(ham)
        print(f"✅ Deneme {deneme}: geçerli")
        print(fatura.model_dump_json(indent=2))
        break
    except ValidationError as hata:
        print(f"❌ Deneme {deneme}: {hata.errors()[0]['msg']}")
        print(f"   Ham cevap: {ham}")
        if deneme == MAX_ONARIM:
            print("Onarılamadı -> insan kontrolüne gönder")
            break
        mesajlar.append({"role": "assistant", "content": ham})
        mesajlar.append({"role": "user", "content": f"Cevabın doğrulamadan geçmedi: {hata.errors()[0]['msg']}. Metne tekrar bak ve düzelt."})
