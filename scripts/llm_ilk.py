from ollama import chat

cevap = chat(
    model="qwen2.5:3b",
    messages=[
        {"role": "system", "content": "Sen kısa ve net cevap veren bir asistansın."},
        {"role": "user", "content": "Bu metindeki satıcıyı ve toplam tutarı söyle: 'ABC MMC firmasından 3 kalem aldım, toplam 25,50 AZN ödedim.'"},
    ],
    options={"temperature": 0},
)

print("CEVAP:", cevap.message.content)
print("Giriş token:", cevap.prompt_eval_count)
print("Çıkış token:", cevap.eval_count)
print("Süre (sn):", round(cevap.total_duration / 1e9, 2))
