from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.schemas.role import AssignRoleSchema



def assign_role_service(
    data: AssignRoleSchema,
    db: Session
):
    user = db.query(User).filter(
        User.id == data.user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    role = db.query(Role).filter(
        Role.id == data.role_id
    ).first()

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    existing_mapping = db.query(UserRole).filter(
        UserRole.user_id == data.user_id
    ).first()

    if existing_mapping:
        existing_mapping.role_id = data.role_id
    else:
        new_mapping = UserRole(
            user_id=data.user_id,
            role_id=data.role_id
        )
        db.add(new_mapping)

    db.commit()

    return {
        "message": f"Role assigned successfully: {role.name}"
    }


def get_all_roles_service(db:Session):
    roles  = db.query(Role).all()

    return roles