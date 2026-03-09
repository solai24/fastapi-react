from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class MediaFile(Base):
    __tablename__ = "media_files"

    id = Column(Integer, primary_key=True)
    blog_id = Column(Integer, ForeignKey("blogs.id"))
    file_url = Column(String(255), nullable=False)
    thumbnail_url = Column(String(255))
    duration = Column(Integer)
    format = Column(String(10))
    size = Column(Integer)

    created_at = Column(DateTime, default=datetime.utcnow)

    blog = relationship("Blog", back_populates="media")
