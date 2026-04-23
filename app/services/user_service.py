from app.models.user import User
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.schemas.user import UpdateUserStatusSchema


def get_all_user_service(db:Session):
    users = db.query(User).all()
    return users

def get_user_by_id_service(user_id:int, db:Session):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code = 404, detial="User not found")
    
    return user



def update_user_status_service(user_id:int, data:UpdateUserStatusSchema,db:Session):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail = "User not found")
    
    user.is_active = data.is_active

    db.commit()
    db.refresh(user)

    return {
        "message":"User status updated successfully",
        "user_id": user.id,
        "is_active":user.is_active
     }


def delete_user_service(user_id:int, db:Session):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail = "User not found")
    
    db.delete(user)
    db.commit()

    return {
        "message": "User deleted successfully",
        "deleted_user_id":user_id
    }