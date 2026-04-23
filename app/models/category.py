from sqlalchemy import Column , Integer , String, DateTime
from datetime import datetime

from app.database import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index = True)
    names = Column(String, unique=True, nullable = False)
    description = Column(DateTime, default=datetime.utcnow)
     