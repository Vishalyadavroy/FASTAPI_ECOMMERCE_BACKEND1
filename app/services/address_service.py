from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.address import Address
from app.schemas.address import CreateAddressSchema ,UpdateAddressSchema


def create_address_service(
    data: CreateAddressSchema,
    current_user,
    db: Session
):
    # If setting default address
    if data.is_default:
        old_default = db.query(Address).filter(
            Address.user_id == current_user.id,
            Address.is_default.is_(True)
        ).all()

        for address in old_default:
            address.is_default = False

    new_address = Address(
        user_id=current_user.id,
        full_name=data.full_name,
        phone=data.phone,
        city=data.city,
        state=data.state,
        pincode=data.pincode,
        full_address=data.full_address,
        is_default=data.is_default
    )

    db.add(new_address)
    db.commit()
    db.refresh(new_address)

    return {
        "message": "Address added successfully",
        "address": new_address
    }


def get_my_addresses_service(current_user,db:Session):
    address=db.query(Address).filter(Address.user_id ==current_user.id).order_by(Address.id.desc()).all()
    return address 

def update_address_service(address_id:int,data:UpdateAddressSchema, current_user, db:Session):
    address = db.query(Address).filter(
        Address.id == address_id,
        Address.user_id == current_user.id
    ).first()

    if not address:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )
    
    # If setting new default
    if data.is_default:
        old_default = db.query(Address).filter(
            Address.user_id == current_user.id,
            Address.is_default.is_(True)
        ).all()

        for item in old_default:
            item.is_default = False

    address.full_name = data.full_name
    address.phone = data.phone
    address.city = data.city
    address.state = data.state
    address.pincode = data.pincode
    address.full_address = data.full_address
    address.is_default = data.is_default

    db.commit()
    db.refresh(address)

    return {
        "message": "Address updated successfully",
        "address": address
    }
    

def delete_address_service(
    address_id: int,
    current_user,
    db: Session
):
    address = db.query(Address).filter(
        Address.id == address_id,
        Address.user_id == current_user.id
    ).first()

    if not address:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    db.delete(address)
    db.commit()

    return {
        "message": "Address deleted successfully",
        "deleted_address_id": address_id
    }