from pydantic import BaseModel
from datetime import datetime


class CreatePaymentSchema(BaseModel):
    order_id: int
    payment_method: str


class UpdatePaymentStatusSchema(BaseModel):
    payment_status: str
    transaction_id: str | None = None


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    payment_method: str
    amount: float
    payment_status: str
    transaction_id: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True