from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from .base import Base


class InferenceResult(Base):
    __tablename__ = "inference_results"

    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey("inference_tasks.id"))

    result_json = Column(JSONB)

    created_at = Column(DateTime, default=datetime.utcnow)