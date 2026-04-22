from pydantic import BaseModel , Field
from typing import List , Optional

  

class ProductBase(BaseModel):  # base model for product
    name: str = Field(..., description="Name of the product")
    description: Optional[str] = Field(None, description="Description of the product")
    price: float = Field(..., gt=0, description="Price of the product")
    stock: int = Field(..., ge=0, description="Stock quantity of the product")
    image_url: Optional[str] = Field(None, description="URL of the product image")

class ProductCreate(ProductBase):  # model for creating a new product
    pass

class ProductUpdate(BaseModel):  # model for updating an existing product
    name: Optional[str] = Field(None, description="Name of the product")
    description: Optional[str] = Field(None, description="Description of the product")
    price: Optional[float] = Field(None, gt=0, description="Price of the product")
    stock: Optional[int] = Field(None, ge=0, description="Stock quantity of the product")
    image_url: Optional[str] = Field(None, description="URL of the product image")

class ProductResponse(ProductBase):  # model for product response
    id: int

    class Config:
        from_attributes = True

class pronductimage(BaseModel):  # model for product image response
    id: int
    url: str

    class Config:
        from_attributes = True


class ProductListResponse(BaseModel):  # model for list of products response
    products: List[ProductResponse]
    total: int
    page: int
    size: int

    class Config:
        from_attributes = True

class productsearch(BaseModel):  # model for product search response
    name: Optional[str] = Field(None, description="Name of the product")
    min_price: Optional[float] = Field(None)
    max_price: Optional[float] = Field(None)
    in_stock: Optional[bool] = Field(None)

class productfilter(BaseModel):  # model for product filter response
    category: Optional[str] = Field(None, description="Category of the product")
    min_price: Optional[float] = Field(None, gt=0, description="Minimum price of the product")
    max_price: Optional[float] = Field(None, gt=0, description="Maximum price of the product")
    in_stock: Optional[bool] = Field(None, description="Filter products that are in stock")

    

class productrating(BaseModel):  # model for product rating response
    product_id: int
    average_rating: float = Field(..., ge=0, le=5, description="Average rating of the product")
    total_reviews: int = Field(..., ge=0, description="Total number of reviews for the product")