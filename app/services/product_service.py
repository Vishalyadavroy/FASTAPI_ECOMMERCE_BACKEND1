from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.category import Category
from app.schemas.product import ProductCreate ,ProductUpdate


def create_product_service(data:ProductCreate,db:Session):
    category = db.query(Category).filter(Category.id == data.category_id).first()

    if not category:
        raise HTTPException(status_code = 404, detail = "Category not found")

    new_product = Product(
        name = data.name,
        description=data.description,
        price = data.price,
        stock = data.stock,
        category_id = data.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {
    "message":"product created successfully",
    "product": new_product
    }




def get_all_products_service(db:Session):
    products = db.query(Product).all()
    return products

def get_products_by_id_service(product_id:int, db:Session):
    product = db.query(Product).filter(Product.id ==product_id).first()
    if not product:
        raise HTTPException(status_code = 404, detail = "Product not found")
    return product 


def update_product_service(product_id:int, data:ProductUpdate, db:Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404,detail="Product not found")
    
    if data.name is not None:
        product.name = data.name
    
    if data.description is not None:
        product.description = data.description
    
    if data.price is not None:
        product.price = data.price

    if data.stock is not None:
        product.stock = data.stock


    if data.is_active is not None:
        product.is_active = data.is_active


    if data.category_id is not None:
        category = db.query(Category).filter(
            Category.id == data.category_id
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )
        product.category_id = data.category_id

    db.commit()
    db.refresh(product)
    
    return {
        "message": "Product updated successfully",
        "product": product
    }
  

def delete_product_service(product_id:int, db:Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code = 404 , detail = "Product not found")
    db.delete(product)
    db.commit()

    return {
        "message":"product delete successfully",
        "deleted_product_id":product_id
    }