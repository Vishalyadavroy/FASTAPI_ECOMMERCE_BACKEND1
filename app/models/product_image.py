from sqlalchemy import Column , Integer , String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class ProductImage(Base):
    __tablename__ = "product_images"
    id = Column(Integer, primary_key=True , index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    image_url = Column(String, nullable = False)
    created_at = Column(DateTime, default = datetime.utcnow)
    product = relationship("Product")
    images = relationship(
    "ProductImage",
    back_populates="product",
    cascade="all, delete"
    )
    product = relationship(
    "Product",
    back_populates="images"
    )
                        