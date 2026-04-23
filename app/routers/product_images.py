from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_admin
from app.schemas.product_image import ProductImageCreate
from app.services.product_image_service import create_product_image_service ,get_product_images_service,delete_product_image_service,get_all_product_images_service

router = APIRouter(
    prefix="/product-images",
    tags=["Product Images"]
)


@router.post("/")
def create_product_image(
    data: ProductImageCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return create_product_image_service(
        data,
        db
    )

@router.get("/{product_id}")
def get_product_images(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_product_images_service(
        product_id,
        db
    )


@router.delete("/{image_id}")
def delete_product_image(
    image_id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return delete_product_image_service(
        image_id,
        db
    )



@router.get("/")
def get_all_product_images(
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return get_all_product_images_service(db)