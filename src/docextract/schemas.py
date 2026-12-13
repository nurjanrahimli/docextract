from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

ParaBirimi = Literal["AZN", "TL", "USD", "EUR"]


def noktali_tarihi_cevir(deger):
    if isinstance(deger, str) and deger.count(".") == 2:
        gun, ay, yil = deger.split(".")
        return f"{yil}-{ay}-{gun}"
    return deger


def tarih_mantikli_mi(deger):
    if deger is not None and not (2000 <= deger.year <= 2100):
        raise ValueError("tarih 2000 ile 2100 arasinda olmali")
    return deger


class LineItem(BaseModel):
    name: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(ge=0)


class Invoice(BaseModel):
    vendor: str
    total: float
    currency: ParaBirimi = "AZN"
    invoice_date: date | None = None
    items: list[LineItem] = []

    @field_validator("invoice_date", mode="before")
    @classmethod
    def _tarih_cevir(cls, deger):
        return noktali_tarihi_cevir(deger)

    @field_validator("invoice_date")
    @classmethod
    def _tarih_kontrol(cls, deger):
        return tarih_mantikli_mi(deger)


class InvoiceLLM(BaseModel):
    vendor: str
    total: float
    currency: ParaBirimi
    invoice_date: str | None
    items: list[LineItem]


class Contract(BaseModel):
    contract_number: str | None = None
    parties: list[str] = Field(min_length=2)
    start_date: date | None = None
    end_date: date | None = None
    total_value: float | None = Field(default=None, ge=0)
    currency: ParaBirimi = "AZN"
    termination_notice_days: int | None = Field(default=None, ge=0)

    @field_validator("start_date", "end_date", mode="before")
    @classmethod
    def _tarih_cevir(cls, deger):
        return noktali_tarihi_cevir(deger)

    @field_validator("start_date", "end_date")
    @classmethod
    def _tarih_kontrol(cls, deger):
        return tarih_mantikli_mi(deger)

    @model_validator(mode="after")
    def _bitis_baslangictan_sonra(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValueError("bitis tarihi baslangictan once olamaz")
        return self


class ContractLLM(BaseModel):
    contract_number: str | None
    parties: list[str]
    start_date: str | None
    end_date: str | None
    total_value: float | None
    currency: ParaBirimi
    termination_notice_days: int | None
