from pydantic import BaseModel , EmailStr
from typing import Optional


class UserRegister(BaseModel):
    full_name:str
    username:Optional[str] = None
    email: EmailStr
    password:str


class UpdateUserStatusSchema(BaseModel):
    is_active:bool