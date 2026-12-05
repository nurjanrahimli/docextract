from ollama import chat
from pydantic import ValidationError

from docextract.schemas import Invoice

MAX_ONARIM = 2
metin = "ABC MMC firmasından 3 adet kalem aldım, tanesi 8,50 AZN. Toplam 25,50 AZN ödedim."

# Deneme için ilk cevabı bilerek bozuk veriyoruz: unit_price 8.5 olmalıydı
ham = '{"vendor": "ABC MMC", "total": 25.5, "currency": "AZN", "items": [{"description": "kalem", "quantity": 3, "unit_price": 25.5}]}'

mesajlar = [
    {"role": "system", "content": "Metinden fatura bilgilerini çıkar. Yalnızca metinde yazanı kullan."},
    {"role": "user", "content": metin},
    {"role": "assistant", "content": ham},
]

for deneme in range(MAX_ONARIM + 1):
    try:
        fatura = Invoice.model_validate_json(ham)
        print(f"✅ Deneme {deneme}: geçerli -> {fatura}")
        break
    except ValidationError as hata:
        print(f"❌ Deneme {deneme}: {hata.errors()[0]['msg']}")
        if deneme == MAX_ONARIM:
            print("Onarılamadı -> insan kontrolüne gönder")
            break
        mesajlar.append({"role": "user", "content": f"Cevabın doğrulamadan geçmedi: {hata.errors()[0]['msg']}. Metne tekrar bak ve düzeltilmiş JSON'u ver."})
        cevap = chat(model="qwen2.5:3b", messages=mesajlar, format=Invoice.model_json_schema(), options={"temperature": 0})
        ham = cevap.message.content
        mesajlar.append({"role": "assistant", "content": ham})
        print(f"   Model yeni cevap verdi: {ham}")
