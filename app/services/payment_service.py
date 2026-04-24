from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.payment import Payment
from app.schemas.payment import CreatePaymentSchema, UpdatePaymentStatusSchema


def create_payment_service(data:CreatePaymentSchema,current_user, db:Session):
    order =db.query(Order).filter(Order.id == data.order_id, Order.user_id == current_user.id).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    
    # Prevent duplicate payment
    existing_payment = db.query(Payment).filter(
        Payment.order_id == data.order_id
    ).first()

    if existing_payment:
        raise HTTPException(
            status_code=400,
            detail="Payment already exists for this order"
        )
    
    new_payment = Payment(
        order_id=data.order_id,
        payment_method=data.payment_method,
        amount=order.total_amount,
        payment_status="pending"
    )



    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return {
        "message": "Payment created successfully",
        "payment": new_payment
    }


def get_my_payments_service(current_user,db:Session):
    payments = db.query(Payment).join(Order).filter(Order.user_id == current_user.id).order_by(Payment.id.desc()).all()
    return payments


def update_payment_status_service(
        payment_id:int,
        data:UpdatePaymentStatusSchema,
        db:Session
):
    
    payment =db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    payment.payment_status = data.payment_status
    payment.transaction_id = data.transaction_id

    db.commit()
    db.refresh(payment)

    return {
        "message": "Payment status updated successfully",
        "payment_id": payment.id,
        "new_status": payment.payment_status,
        "transaction_id": payment.transaction_id
    }