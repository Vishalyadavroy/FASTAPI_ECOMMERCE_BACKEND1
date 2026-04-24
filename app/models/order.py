from sqlalchemy import (Column, Integer, ForeignKey,String,Float, DateTime)
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer,primary_key=True, index=True)
    user_id =Column(Integer, ForeignKey("users.id"), nullable=False)
    total_amount = Column(Float, nullable =False)
    status = Column(String, default = "pending") 
    # pending / confirmed / shipped / delivered / cancelled

    created_at =Column(DateTime,default=datetime.utcnow)

    user = relationship("User")

