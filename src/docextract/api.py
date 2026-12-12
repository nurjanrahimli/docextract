from fastapi import FastAPI

from docextract.schemas import Invoice

app = FastAPI(title="DocExtract")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/invoices/validate")
def validate_invoice(invoice: Invoice) -> Invoice:
    return invoice
