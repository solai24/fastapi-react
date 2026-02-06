# from sqlalchemy import Column, Integer, String, Boolean
# from database import Base
from sqlalchemy import Column, Integer, String, Boolean
# from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    password = Column(String, nullable=True)
    is_google = Column(Boolean, default=False)
    is_active = Column(Boolean, default=False)
    role = Column(String, default="user")
