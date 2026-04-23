from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class Permission(Base): 
    __tablename__ = "permissions"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, unique=True, nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )