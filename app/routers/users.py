from fastapi import APIRouter ,Depends
from app.dependencies import get_current_user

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