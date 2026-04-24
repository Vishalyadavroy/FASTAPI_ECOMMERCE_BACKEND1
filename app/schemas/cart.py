from pydantic import BaseModel
from  datetime import datetime

class AddToCartSchema(BaseModel):
    product_id: int
    quality: int

class UpdateCartSchema(BaseModel):
    quality:int

class CartResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quality: int
    created_at:datetime


    class Config:
        from_attributes = True