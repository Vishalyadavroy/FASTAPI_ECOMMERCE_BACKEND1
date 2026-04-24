from sqlalchemy import(Column, Integer, String, ForeignKey, Boolean, DateTime)
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Address(Base):
    __tablename__ = "addresses"
    id = Column(Integer,primary_key=True,index  = True)
    user_id = Column(Integer, ForeignKey("users.id"),index = True)
    full_name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    city = Column(String,nullable=False)
    state=Column(String, nullable=False)
    full_address = Column(String, nullable=False)
    is_default = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user =relationship("User")
    