from app.db.session import engine
from app.db.base import Base

# Import all models here
from app.models import *  # noqa

def init_db():
    print("📦 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    init_db()
