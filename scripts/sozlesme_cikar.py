import logging
from pathlib import Path

from docextract.llm import yapili_cikar
from docextract.okuyucular import dokuman_oku
from docextract.schemas import Contract, ContractLLM

logging.basicConfig(level=logging.INFO)

metin = dokuman_oku(Path("samples/muqavile_1.docx"))
sozlesme = yapili_cikar(metin, ContractLLM, hedef=Contract)
print(sozlesme.model_dump_json(indent=2))
