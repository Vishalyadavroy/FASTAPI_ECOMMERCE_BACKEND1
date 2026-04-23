from pydantic import BaseModel
from datetime import datetime

class ProductImageCreate(BaseModel):
    product_id:int
    image_url:str

class ProductImageResponse(BaseModel):
    id:int
    product_id:int
    image_url:str
    created_at:datetime


    class Config:
        from_attributes = True