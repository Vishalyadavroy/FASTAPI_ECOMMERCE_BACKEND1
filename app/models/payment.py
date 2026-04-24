from sqlalchemy import (Column,  Integer,String,Float,ForeignKey,DateTime)
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer,primary_key=True,index=True)
    order_id = Column(  Integer,ForeignKey("orders.id"),nullable=False,  unique=True)
    payment_method = Column(String,nullable=False)
    
    # UPI / Card / COD / Net Banking
    amount = Column(Float,  nullable=False)
    payment_status = Column(String,default="pending")
    
    # pending / paid / failed / refunded
    transaction_id = Column(String,nullable=True)
    created_at = Column(DateTime,default=datetime.utcnow)
    order = relationship("Order")