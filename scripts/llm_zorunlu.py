from datetime import date
from typing import Literal

from ollama import chat

from docextract.schemas import Invoice


class InvoiceLLM(Invoice):
    invoice_date: date | None
    currency: Literal["AZN", "TL", "USD"]


print("Zorunlu alanlar:", InvoiceLLM.model_json_schema()["required"])

metin = "ABC MMC firmasından 2026-12-05 tarihinde 3 adet kalem aldım, tanesi 8,50 TL. Toplam 25,50 TL ödedim."

cevap = chat(
    model="qwen2.5:3b",
    messages=[
        {"role": "system", "content": "Metinden fatura bilgilerini çıkar. Yalnızca metinde yazanı kullan, uydurma. Bulamadığın alana null yaz."},
        {"role": "user", "content": metin},
    ],
    format=InvoiceLLM.model_json_schema(),
    options={"temperature": 0},
)

print("HAM CEVAP:", cevap.message.content)
print("DOĞRULANMIŞ:", InvoiceLLM.model_validate_json(cevap.message.content))
