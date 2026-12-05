from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class LineItem(BaseModel):
    description: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class Invoice(BaseModel):
    vendor: str = Field(min_length=1)
    invoice_date: date | None = None
    total: float = Field(gt=0)
    currency: Literal["AZN", "TL", "USD"] = "AZN"
    items: list[LineItem] = []

    @field_validator("total", mode="before")
    @classmethod
    def virgulu_noktaya_cevir(cls, v):
        if isinstance(v, str):
            if "," in v and "." in v:
                # İki işaret de var: en sağdaki ondalık ayırıcıdır
                if v.rfind(",") > v.rfind("."):
                    v = v.replace(".", "").replace(",", ".")   # TR: 1.250,50
                else:
                    v = v.replace(",", "")                     # ABD: 1,250.50
            elif "," in v:
                v = v.replace(",", ".")                        # 99,90
        return v

    @model_validator(mode="after")
    def toplam_kontrol(self):
        if self.items:
            hesap = sum(i.quantity * i.unit_price for i in self.items)
            if abs(hesap - self.total) > 0.01:
                raise ValueError(f"Satır toplamı {hesap}, ama total {self.total}")
        return self


class InvoiceSummary(BaseModel):
    vendor: str
    item_count: int
    total: float
    currency: str
