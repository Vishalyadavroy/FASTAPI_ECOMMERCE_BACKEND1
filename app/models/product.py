from sqlalchemy import(Column, Integer,String ,Float,ForeignKey, Boolean, DateTime)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base

class Product(Base):
    __tablename__ = "products"

    id=Column(Integer, primary_key=True, index = True)
    name = Column(String, nullable=False)
    description = Column(String, nullable = True)
    price = Column(Float,nullable = False)
    stock = Column(Boolean, default=True)
    category_id = Column(Integer, ForeignKey("categories.id"),nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    category = relationship("Category")