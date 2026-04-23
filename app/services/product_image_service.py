from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.product_image import ProductImage
from app.schemas.product_image import ProductImageCreate


def create_product_image_service(
    data: ProductImageCreate,
    db: Session
):
    # Check product exists
    product = db.query(Product).filter(
        Product.id == data.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    # Create image record
    new_image = ProductImage(
        product_id=data.product_id,
        image_url=data.image_url
    )

    db.add(new_image)
    db.commit()
    db.refresh(new_image)

    return {
        "message": "Product image added successfully",
        "image": new_image
    }


def get_product_images_service(
    product_id: int,
    db: Session
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    images = db.query(ProductImage).filter(
        ProductImage.product_id == product_id
    ).all()

    return images


def delete_product_image_service(
    image_id: int,
    db: Session
):
    image = db.query(ProductImage).filter(
        ProductImage.id == image_id
    ).first()

    if not image:
        raise HTTPException(
            status_code=404,
            detail="Image not found"
        )

    db.delete(image)
    db.commit()

    return {
        "message": "Product image deleted successfully",
        "deleted_image_id": image_id
    }


def get_all_product_images_service(
    db: Session
):
    images = db.query(ProductImage).all()

    return images