from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from datetime import datetime
from .base import Base


class InferenceTask(Base):
    __tablename__ = "inference_tasks"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    image_id = Column(Integer, ForeignKey("images.id"))

    status = Column(String, default="pending")

    created_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime, nullable=True)