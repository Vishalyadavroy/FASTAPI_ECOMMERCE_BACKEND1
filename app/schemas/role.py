from pydantic import BaseModel , Field , EmailStr
from typing import Optional , List


class RoleBase(BaseModel): # base model for role
    name: str = Field(..., description="Role name (admin, seller, customer)")
    description: Optional[str] = None



class RoleCreate(RoleBase): # model for creating a new role
    permissions: Optional[List[str]] = None



class RoleUpdate(BaseModel):   # model for updating an existing role
    name: Optional[str] = None
    description: Optional[str] = None
    permissions: Optional[List[str]] = None



class RoleResponse(RoleBase):   # model for role response with id and permissions
    id: int
    permissions: List[str]

    class Config:
        from_attributes = True


class AssignRole(BaseModel):   # model for assigning role to user
    user_id: int
    role_id: int