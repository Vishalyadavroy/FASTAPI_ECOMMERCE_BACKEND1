from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.product import Product
from app.schemas.cart import AddToCartSchema ,UpdateCartSchema




def add_to_cart_service(
        data: AddToCartSchema,
        current_user,
        db:Session
):
    
    product = db.query(Product).filter(Product.id == data.product_id).first()
    if not product:
        raise HTTPException(status_cod = 404, detail = "Product not found" )
    
    existing_cart = db.query(Cart).filter(Cart.user_id == current_user.id, Cart.product_id == data.product_id).first()
    if existing_cart:
        existing_cart.quantity += data.quantity
        db.commit()
        db.refresh(existing_cart)


        return{
            "message":"Cart quantity updated",
            "cart":existing_cart
        }
    

    new_cart = Cart(
        user_id = current_user.id,
        product_id = data.product_id,
        quantity=data.quantity
    )

    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)


    return{
        "message":"Product added to cart successfully",
        "cart":new_cart
    }


def get_my_cart_service(current_user, db:Session):
    cart_items = db.query(Cart).filter(Cart.user_id == current_user.id).all()
    return cart_items 

def update_cart_quantity_service(cart_id:int, data:UpdateCartSchema, current_user, db:Session):
    cart_item = db.query(Cart).filter(Cart.id ==cart_id , Cart.user_id == current_user.id).first()

    if not cart_item:
        raise HTTPException(status_code = 404 , detail = "Cart item not found")
    
    cart_item.quantity = data.quantity
    db.commit()
    db.refresh(cart_item)

    return{
        "message":"Cart quantity updated sucessfully",
        "cart":cart_item
    }


def remove_from_cart_service(cart_id:int, current_user, db:Session):
    cart_item = db.query(Cart).filter(Cart.id ==cart_id, Cart.user_id == current_user.id).first()
    if not cart_item:
        raise HTTPException(status_code=404, detail = "Cart item not found")
    db.delete(cart_item)
    db.commit()

    return {
        "message":"Item reomved from cart successfully",
        "deleted_cart_id":cart_id
    }

def clear_cart_service(current_user, db:Session):
    cart_items = db.query(Cart).filter(Cart.user_id == current_user.id).all()

    if not cart_items:
        raise HTTPException(status_code=404, detial = "Cart is already empty")
    
    for item in cart_items:
        db.delete(item)

    db.commit()

    return {
        "message":"Cart cleared successfully"
    }
    
