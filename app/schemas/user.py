from pydantic import BaseModel , Field , EmailStr 
from typing import Optional , List
from datetime import date, datetime




class UserBase(BaseModel):     # base model for user
    full_name: str = Field(..., max_length=255)
    email: EmailStr
    mobile: str = Field(..., min_length=10, max_length=15)

    # Personal Info
    dob: Optional[date] = None
    gender: Optional[str] = None

    # Address Info
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    postal_code: Optional[str] = None


class UserCreate(UserBase):  # model for creating a new user
    user : str = Field(..., description="Email address or phone number")
    password: str = Field(..., min_length=6, max_length=100)



class UserUpdate(BaseModel): # model for updating user information
    full_name: Optional[str] = Field(None, max_length=255)
    email: Optional[EmailStr] = Field(None , description="Email address")
    mobile: Optional[str] = Field(None, min_length=10, max_length=15)
    dob: Optional[date] = Field(None)
    gender: Optional[str] = Field(None)

    address: Optional[str] = Field(None)
    city: Optional[str] = Field(None)
    state: Optional[str] = Field(None)
    country: Optional[str] = Field(None)
    postal_code: Optional[str] = Field(None)



class UserResponse(UserBase):   # model for user response
    id: int
    role: str
    is_active: bool
    is_verified: bool

    class Config:
        from_attributes = True


class UserInDB(UserResponse):    # model for user in database with hashed password
    hashed_password: str 