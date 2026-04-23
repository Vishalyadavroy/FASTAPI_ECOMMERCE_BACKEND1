from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_admin
from app.schemas.product import ProductCreate ,ProductUpdate
from app.services.product_service import(create_product_service,
                                         get_all_products_service ,
                                         get_products_by_id_service ,
                                         update_product_service,
                                         delete_product_service
                                         )


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/")
def create_product(data:ProductCreate, db:Session=Depends(get_db), current_admin = Depends(get_current_admin)):
    return create_product_service(data, db)


@router.get("/")
def get_all_products(db:Session=Depends(get_db)):
    return get_all_products_service(db)


@router.get("/{product_id}")
def get_product_by_id(product_id:int, db:Session=Depends(get_db)):
    return get_products_by_id_service(db) 


@router.put("/{product_id}")
def update_product(product_id:int, data:ProductUpdate,db:Session=Depends(get_db),current_admin = Depends(get_current_admin)):
    return update_product_service(product_id, data, db)


@router.delete("/{product_id}")
def delete_product(
    product_id:int,
    db:Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return delete_product_service(product_id, db)