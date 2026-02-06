from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, google, upload

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(google.router, prefix="/auth", tags=["Google"])
api_router.include_router(upload.router, prefix="/media", tags=["Upload"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])