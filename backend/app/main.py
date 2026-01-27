from fastapi import FastAPI
from .database import Base, engine
from .routes import auth, google
from starlette.middleware.sessions import SessionMiddleware
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import SESSION_SECRET_KEY

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],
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

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(google.router, tags=["Google"])

@app.get("/")
def root():
    return {"status": "API Running"}
