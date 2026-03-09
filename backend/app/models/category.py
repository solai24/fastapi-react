from sqlalchemy import Column, Integer, String, Text, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

blog_categories = Table(
    "blog_categories",
    Base.metadata,
    Column("blog_id", Integer, ForeignKey("blogs.id")),
    Column("category_id", Integer, ForeignKey("categories.id")),
)

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True)
    description = Column(Text)
