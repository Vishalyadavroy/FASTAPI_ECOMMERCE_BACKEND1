from pydantic import BaseModel , Field , EmailStr
from typing import Optional , List
from datetime import datetime , date




class OrderItem(BaseModel):   # model for individual order item
    product_id: int
    name: str
    price: float
    quantity: int
    total_price: float


class OrderCreate(BaseModel):  # model for creating a new order
    items: List[OrderItem]
    total_amount: float
    shipping_address: str
    order_date: datetime = Field(default_factory=datetime.utcnow)


class ShippingAddress(BaseModel):   # model for shipping address in order response
    full_name: str
    mobile: str
    address: str
    city: str
    state: str
    country: str
    postal_code: str



class OrderCreate(BaseModel):    # model for creating a new order with detailed shipping address
    items: List[OrderItem]
    shipping_address: ShippingAddress
    payment_method: str = Field(..., description="cod / upi / card")



class OrderStatusUpdate(BaseModel):
    status: str  # pending / confirmed / shipped / delivered / cancelled



class OrderResponse(BaseModel):   # model for order response 
    id: int
    user_id: int
    items: List[OrderItem]
    total_amount: float

    status: str
    payment_status: str

    shipping_address: ShippingAddress

    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):   # order list response model 
    total: int
    page: int
    size: int
    orders: List[OrderResponse]



class CancelOrder(BaseModel):     # order cancellation model
    order_id: int
    reason: Optional[str] = None