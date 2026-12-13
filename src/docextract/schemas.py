from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class LineItem(BaseModel):
    name: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(ge=0)


class Invoice(BaseModel):
    vendor: str
    total: float
    currency: Literal["AZN", "TL", "USD", "EUR"] = "AZN"
    invoice_date: date | None = None
    items: list[LineItem] = []

    @field_validator("invoice_date", mode="before")
    @classmethod
    def noktali_tarihi_cevir(cls, deger):
        if isinstance(deger, str) and deger.count(".") == 2:
            gun, ay, yil = deger.split(".")
            return f"{yil}-{ay}-{gun}"
        return deger

    @field_validator("invoice_date")
    @classmethod
    def tarih_mantikli_mi(cls, deger):
        if deger is not None and not (2000 <= deger.year <= 2100):
            raise ValueError("fatura tarihi 2000 ile 2100 arasinda olmali")
        return deger


class InvoiceLLM(BaseModel):
    vendor: str
    total: float
    currency: Literal["AZN", "TL", "USD", "EUR"]
    invoice_date: str | None
    items: list[LineItem]
