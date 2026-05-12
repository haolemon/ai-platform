from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from .base import Base


class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    file_path = Column(String, nullable=False)
    file_name = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)