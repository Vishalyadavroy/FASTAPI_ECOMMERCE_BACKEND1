from pydantic import BaseModel, Field , EmailStr
from typing import Optional
from datetime import datetime , date





class PaymentBase(BaseModel):    # base model for payment
    order_id: int 
    amount: float = Field(gt=0)
    currency: str = "INR"
    method: str = Field(..., description="card / upi / netbanking / cod")


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(BaseModel):   # model for updating payment information
    amount: Optional[float] = Field(None, gt=0)
    method: Optional[str] = Field(None, description="card / upi / netbanking / cod")
    status: Optional[str] = Field(None, description="pending / completed / failed")



class PaymentResponse(PaymentBase):   # model for payment response with id and status
    id: int
    status: str
    transaction_id: Optional[str] = None
    payment_gateway: Optional[str] = None
    paid_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PaymentVerify(BaseModel):   # model for verifying payment (for Razorpay/Stripe)
    order_id: int
    transaction_id: str
    signature: Optional[str] = None  # for Razorpay/Stripe verification




class RefundRequest(BaseModel):   # model for requesting a refund
    payment_id: int
    reason: Optional[str] = None




class RefundResponse(BaseModel):   # model for rrefund response with id and status
    id: int
    payment_id: int
    amount: float
    status: str  # pending / processed / failed

    class Config:
        from_attributes = True