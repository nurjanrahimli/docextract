from typing import Literal

from pydantic import BaseModel


class Invoice(BaseModel):
    vendor: str
    total: float
    currency: Literal["AZN", "TL", "USD", "EUR"] = "AZN"
