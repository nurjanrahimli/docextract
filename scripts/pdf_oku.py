import pdfplumber

with pdfplumber.open("samples/fatura_1.pdf") as pdf:
    print("Sayfa sayısı:", len(pdf.pages))
    metin = pdf.pages[0].extract_text()

print("----- ÇIKARILAN METİN -----")
print(metin)
