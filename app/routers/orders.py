from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_user
from app.services.order_service import place_order_service,get_my_orders_service ,get_single_order_service

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/")
def place_order(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return place_order_service(
        current_user,
        db
    )


@router.get("/")
def get_my_orders(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_my_orders_service(
        current_user,
        db
    )

@router.get("/{order_id}")
def get_single_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_single_order_service(
        order_id,
        current_user,
        db
    )

