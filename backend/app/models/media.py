from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.sql import func
from datetime import datetime
from app.db.base import Base

class Media(Base):
    __tablename__ = "media"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    original_name = Column(String, nullable=False) 
    file_type = Column(String, nullable=False)   # audio | video | document
    file_path = Column(String, nullable=False)
    file_url = Column(String, nullable=False)
    mime_type = Column(String, nullable=False)
    duration = Column(Float, nullable=True)  # seconds
    size = Column(Integer)

    uploaded_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
