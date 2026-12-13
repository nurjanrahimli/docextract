from pathlib import Path

from docextract.llm import yapili_cikar
from docextract.okuyucular import dokuman_oku
from docextract.schemas import Invoice

metin = dokuman_oku(Path("samples/fatura_1.pdf"))
fatura = yapili_cikar(metin, Invoice)
print(fatura.model_dump_json(indent=2))
