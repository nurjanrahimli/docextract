from pathlib import Path

from docextract.llm import yapili_cikar
from docextract.okuyucular import dokuman_oku
from docextract.schemas import Invoice, InvoiceLLM

metin = dokuman_oku(Path("samples/fatura_1.pdf"))
taslak = yapili_cikar(metin, InvoiceLLM)
print("TASLAK (LLM):", taslak.model_dump_json())
fatura = Invoice.model_validate(taslak.model_dump())
print("RESMI FORM:")
print(fatura.model_dump_json(indent=2))
