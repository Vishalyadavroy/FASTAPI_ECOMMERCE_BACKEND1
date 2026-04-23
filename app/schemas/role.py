from pydantic import BaseModel

class AssignRoleSchema(BaseModel):
    user_id:int 
    role_id:int