from pydantic import BaseModel , EmailStr , Field
from typing import Optional


class UserRegister(BaseModel):          # model for user registration
     full_name: str 
     username : str
     email: EmailStr
     password: str = Field(..., min_length=6, max_length=100)
     

class UserLogin(BaseModel):         # model for user login 
    username:Optional[str] = Field(None, description="Email address or phone number")
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)


class Token(BaseModel):              # token response models 
    access_token: str
    token_type: str = "bearer"



class TokenData(BaseModel):           # token data model for authentication
    user_id: Optional[int] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None


class PasswordResetRequest(BaseModel):  # password reset request model
    email: EmailStr



class PasswordResetConfirm(BaseModel):   # password reset confirmation model
    token: str
    new_password: str = Field(min_length=6, max_length=100) 



class ChangePassword(BaseModel):          # change password model
    old_password: str
    new_password: str = Field(min_length=6, max_length=100)



class OTPRequest(BaseModel):
    mobile: str = Field(..., min_length=10, max_length=15)


class OTPVerify(BaseModel):
    mobile: str = Field(..., min_length=10, max_length=15)
    otp: str = Field(..., min_length=4, max_length=6)



class UserRole(BaseModel):                  # role base model RBAC
    role: str  # "admin", "customer", "seller" 




class nothing(BaseModel):
    pass