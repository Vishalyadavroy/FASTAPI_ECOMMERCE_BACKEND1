from fastapi import APIRouter , Depends 
from sqlalchemy.orm import Session

from app.schemas.user import UserRegister
from app.schemas.auth import UserLogin
from app.dependencies import get_db
from app.services.auth_service import register_user_service ,login_user_service


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register_user(user: UserRegister, db: Session = Depends(get_db)):
    return register_user_service(user, db)



@router.post("/login")
def login_user(user:UserLogin, db:Session = Depends(get_db)):
   return login_user_service(user, db)