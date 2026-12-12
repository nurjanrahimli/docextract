from fastapi import FastAPI, HTTPException

from docextract.db import get_connection
from docextract.schemas import Invoice

app = FastAPI(title="DocExtract")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/invoices/validate")
def validate_invoice(invoice: Invoice) -> Invoice:
    return invoice


@app.post("/invoices", status_code=201)
def create_invoice(invoice: Invoice) -> dict[str, int]:
    with get_connection() as conn:
        row = conn.execute(
            "INSERT INTO invoices (vendor, total, currency, invoice_date) "
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (invoice.vendor, invoice.total, invoice.currency, invoice.invoice_date),
        ).fetchone()
    return {"id": row[0]}


@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int) -> Invoice:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT vendor, total, currency, invoice_date FROM invoices WHERE id = %s",
            (invoice_id,),
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Fatura bulunamadi")
    return Invoice(vendor=row[0], total=row[1], currency=row[2], invoice_date=row[3])
