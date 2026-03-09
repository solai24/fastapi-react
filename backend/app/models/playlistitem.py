from sqlalchemy import Column, Integer, ForeignKey
from app.db.base import Base

class PlaylistItem(Base):
    __tablename__ = "playlist_items"

    id = Column(Integer, primary_key=True)
    playlist_id = Column(Integer, ForeignKey("playlists.id"))
    blog_id = Column(Integer, ForeignKey("blogs.id"))
    position = Column(Integer)
