from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.role import AssignRoleSchema
from app.services.role_service import assign_role_service
from app.services.role_service import get_all_roles_service


from app.dependencies import get_current_admin

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)

@router.post("/assign")
def assign_role(data:AssignRoleSchema, db:Session = Depends(get_db), current_admin = Depends(get_current_admin)):
    return assign_role_service(data , db)


@router.get("/")
def get_all_roles(db:Session=Depends(get_db),
    current_admin = Depends(get_current_admin)
    ):

    return get_all_roles_service(db)


