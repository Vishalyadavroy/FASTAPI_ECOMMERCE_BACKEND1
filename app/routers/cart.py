from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_user
from app.services.cart_service import add_to_cart_service ,get_my_cart_service ,update_cart_quantity_service,remove_from_cart_service,clear_cart_service
from app.schemas.cart import AddToCartSchema ,UpdateCartSchema


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)

@router.post("/")
def add_to_cart(data:AddToCartSchema,db:Session = Depends(get_db), current_user = Depends(get_current_user)):
    return add_to_cart_service(data, current_user, db)

@router.get("/")
def get_my_cart(db:Session = Depends(get_db), current_user = Depends(get_current_user)):
    return get_my_cart_service(current_user, db)

@router.put("/{cart_id}")
def update_cart_quantity(
    cart_id:int,
    data:UpdateCartSchema,
    db:Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return update_cart_quantity_service(cart_id, data, current_user , db)

@router.delete("/{cart_id}")
def remove_from_cart(cart_id:int,db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return remove_from_cart_service(cart_id,current_user,db)

@router.delete("/clear")
def clear_cart(db:Session = Depends(get_db), current_user = Depends(get_current_user)):
    return clear_cart_service(current_user,db)