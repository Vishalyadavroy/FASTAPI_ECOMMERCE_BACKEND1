from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_user ,get_current_admin
from app.schemas.payment import CreatePaymentSchema , UpdatePaymentStatusSchema
from app.services.payment_service import create_payment_service, get_my_payments_service,update_payment_status_service

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post("/")
def create_payment(
    data: CreatePaymentSchema,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_payment_service(
        data,
        current_user,
        db
    )


@router.get("/")
def get_my_payments(db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return get_my_payments_service(current_user,db)


@router.put("/{payment_id}/status")
def update_payment_status(payment_id:int, data:UpdatePaymentStatusSchema,db:Session=Depends(get_db),current_admin=Depends(get_current_admin)):
    return update_payment_status_service(payment_id, data ,db)

