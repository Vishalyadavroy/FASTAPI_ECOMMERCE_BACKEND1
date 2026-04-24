from pydantic import BaseModel
from datetime import datetime


class CreateAddressSchema(BaseModel):
    full_name: str
    phone: str
    city: str
    state: str
    pincode: str
    full_address: str
    is_default: bool = False


class UpdateAddressSchema(BaseModel):
    full_name: str
    phone: str
    city: str
    state: str
    pincode: str
    full_address: str
    is_default: bool = False


class AddressResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    phone: str
    city: str
    state: str
    pincode: str
    full_address: str
    is_default: bool
    created_at: datetime

    class Config:
        from_attributes = True