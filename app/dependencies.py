from app.database import SessionLocal
from jose import JWTError ,jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.config import settings
from app.models.user import User


from app.models.user_role import UserRole
from app.models.role import Role


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl = "/auth/login"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(token:str = Depends(oauth2_scheme), db:Session = Depends(get_db)):
    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")
    try:
        payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])

        email: str = payload.get("sub")

        if email is None:
            raise credentials_exception
        
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.email == email).first()

    if user is None:
        raise credentials_exception
    
    return user






def get_current_admin(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_role = db.query(UserRole).filter(
        UserRole.user_id == current_user.id
    ).first()

    if not user_role:
        raise HTTPException(
            status_code=403,
            detail="Access denied. No role assigned."
        )

    role = db.query(Role).filter(
        Role.id == user_role.role_id
    ).first()

    if not role:
        raise HTTPException(
            status_code=403,
            detail="Access denied. Role not found."
        )

    if role.name not in ["Admin", "Super Admin"]:
        raise HTTPException(
            status_code=403,
            detail="Only Admin can perform this action"
        )

    return current_user