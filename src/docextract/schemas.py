from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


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
