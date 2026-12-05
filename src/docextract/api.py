from fastapi import FastAPI, HTTPException

from docextract.db import get_connection
from docextract.schemas import Invoice, InvoiceSummary

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/invoices/validate")
def validate_invoice(invoice: Invoice):
    return invoice


@app.post("/invoices/summary")
def summarize_invoice(invoice: Invoice) -> InvoiceSummary:
    return InvoiceSummary(
        vendor=invoice.vendor,
        item_count=len(invoice.items),
        total=invoice.total,
        currency=invoice.currency,
    )


@app.post("/invoices", status_code=201)
def create_invoice(invoice: Invoice):
    with get_connection() as conn:
        row = conn.execute(
            "INSERT INTO invoices (vendor, total, currency,invoice_date) VALUES (%s, %s, %s, %s) RETURNING id",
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
        raise HTTPException(status_code=404, detail="Fatura bulunamadı")
    return Invoice(vendor=row[0], total=row[1], currency=row[2], invoice_date=row[3])


@app.get("/invoices")
def list_invoices(currency: str | None = None) -> list[Invoice]:
    with get_connection() as conn:
        if currency is None:
            rows = conn.execute("SELECT vendor, total, currency, invoice_date FROM invoices").fetchall()
        else:
            rows = conn.execute(
                "SELECT vendor, total, currency, invoice_date FROM invoices WHERE currency = %s",
                (currency,),
            ).fetchall()
    return [Invoice(vendor=r[0], total=r[1], currency=r[2], invoice_date=r[3]) for r in rows]
