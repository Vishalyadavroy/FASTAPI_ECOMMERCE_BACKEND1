from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.dependencies import get_current_user
from app.schemas.address import CreateAddressSchema ,UpdateAddressSchema
from app.services.address_service import create_address_service  ,get_my_addresses_service , update_address_service, delete_address_service



router = APIRouter(
    prefix = ("/addresses"),
    tags =["Addresses"]
)

@router.post("/")
def create_address(data:CreateAddressSchema, db:Session=Depends(get_db) , current_user =Depends(get_current_user)):
    return create_address_service(data, current_user, db)

@router.get("/")
def get_my_address(db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return get_my_addresses_service(db,current_user)

@router.put("/{address_id}")
def update_address(
    address_id:int,
    data:UpdateAddressSchema,
    db:Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    
    return update_address_service(address_id, db,current_user ,data)


@router.delete("/{address_id}")
def delete_address(address_id: int,db: Session = Depends(get_db),current_user = Depends(get_current_user)):
    return delete_address_service(
        address_id,
        current_user,
        db
    )

