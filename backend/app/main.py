from fastapi import FastAPI
# from .database import Base, engine
# from .routes import auth, google, upload
from app.db.session import engine
from app.db.base import Base
from starlette.middleware.sessions import SessionMiddleware
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings, SESSION_SECRET_KEY
from app.api.v1.api import api_router
from fastapi.staticfiles import StaticFiles
# from app.core.config import SESSION_SECRET_KEY

Base.metadata.create_all(bind=engine)

app = FastAPI()
settings = get_settings()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET_KEY,
    same_site="lax",
    https_only=False
)


# app.include_router(auth.router, prefix="/auth", tags=["Auth"])
# app.include_router(google.router, tags=["Google"])
# app.include_router(upload.router, tags=["Upload"])

@app.get("/")
def root():
    return {"status": "API Running"}

app.include_router(api_router, prefix=settings.API_V1_STR)
app.mount("/app/media", StaticFiles(directory="app/media"))