from fastapi import APIRouter ,Depends
from app.dependencies import get_current_user
from app.dependencies import get_current_admin , get_db
from sqlalchemy.orm import Session
from app.services.user_service import(
     get_user_by_id_service,
     get_all_user_service,
     update_user_status_service ,
     delete_user_service
     )
from app.schemas.user import UpdateUserStatusSchema



router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/profile")
def get_profile(current_user = Depends(get_current_user)):
    return {
        "id":current_user.id,
        "full_name":current_user.full_name,
        "email":current_user.is_active ,
        "is_verified":current_user.is_verified
    }

@router.get("/")
def get_all_users(db:Session =Depends(get_db) , current_admin = Depends(get_current_admin)):
    return get_all_user_service(db)

@router.get("/{user_id}")
def get_user_by_id(db:Session = Depends(get_db) , current_admin = Depends(get_current_admin)):
    return get_user_by_id_service(db)


@router.patch("/{user_id}/status")
def update_user_status(
    user_id:int,
    data:UpdateUserStatusSchema,
    db:Session = Depends(get_current_admin)
    ):
    
    return update_user_status_service(
        user_id,
        data,
        db
    )

@router.delete("/{user_id}")
def delete_user(
    user_id:int,
    db:Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return delete_user_service(
        user_id,
        db
    )
    