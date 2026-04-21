from pydantic import BaseModel , Field , EmailStr
from typing import List, Optional




class PermissionBase(BaseModel):
    name: str = Field(..., description="Unique permission name")
    description: Optional[str] = None


class PermissionCreate(PermissionBase):
    group: Optional[str] = None



class PermissionUpdate(BaseModel):   # model for updating an existing permission
    name: Optional[str] = None
    description: Optional[str] = None



class PermissionResponse(PermissionBase):   # model for permission response with id
    id: int

    class Config:
        from_attributes = True


class AssignPermissionsToRole(BaseModel):  # model for assigning permissions to a role
    role_id: int
    permission_ids: List[int]



class RemovePermissionsFromRole(BaseModel):  # model for removing permissions from a role
    role_id: int
    permission_ids: List[int]
