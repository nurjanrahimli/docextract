from ollama import chat

from docextract.schemas import Invoice

metin = "ABC MMC firmasından 2026-12-05 tarihinde 3 adet kalem aldım, tanesi 8,50 AZN. Toplam 25,50 AZN ödedim."

cevap = chat(
    model="qwen2.5:3b",
    messages=[
        {"role": "system", "content": "Metinden fatura bilgilerini çıkar. Yalnızca metinde yazanı kullan, uydurma."},
        {"role": "user", "content": metin},
    ],
    format=Invoice.model_json_schema(),
    options={"temperature": 0},
)

print("HAM CEVAP:", cevap.message.content)
fatura = Invoice.model_validate_json(cevap.message.content)
print("DOĞRULANMIŞ:", fatura)
