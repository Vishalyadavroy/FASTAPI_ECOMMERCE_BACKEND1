from pydantic import BaseModel , Field
from typing import List , Optional 




class ProductInCart(BaseModel): # model for product in cart
    product_id: int
    name: str
    price: float
    image_url: Optional[str] = None



class CartItemCreate(BaseModel):         # model for adding item to cart
    product_id: int   
    quantity: int = Field(gt=0, description="Quantity must be greater than 0")



class CartItemUpdate(BaseModel):       # model for updating item quantity in cart
    quantity: int = Field(gt=0)



class CartItemResponse(BaseModel):    # model for cart item for current cart response
    id: int
    product: ProductInCart
    quantity: int
    total_price: float

    class Config:
        from_attributes = True


class CartResponse(BaseModel):          # model for total cart response
    user_id: int
    items: List[CartItemResponse]
    total_items: int
    total_amount: float

    class Config:
        from_attributes = True


class CartItemDelete(BaseModel):    # removing item from cart model
    product_id: int