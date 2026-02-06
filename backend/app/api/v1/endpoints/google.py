from fastapi import APIRouter, Request, Depends
from fastapi.responses import RedirectResponse
from app.auth.google_oauth import oauth
from sqlalchemy.orm import Session
from app.auth.google_oauth import oauth
from app.models.user import User
from app.utils.deps import get_db
from app.auth.jwt import create_access_token
from app.core.config import FRONTEND_CALLBACK_URL

router = APIRouter()

@router.get("/login/google")
async def google_login(request: Request):
    redirect_uri = request.url_for("google_callback")
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback/google", name="google_callback")
async def google_callback(request: Request, db: Session = Depends(get_db)):
    token = await oauth.google.authorize_access_token(request)
    userinfo = token.get("userinfo")
    user = db.query(User).filter(User.email == userinfo["email"]).first()
    if not user:
        user = User(email=userinfo["email"], is_google=True)
        db.add(user)
        db.commit()

    jwt_token = create_access_token({"sub": user.email})

    return RedirectResponse(
        f"{FRONTEND_CALLBACK_URL}?token={jwt_token}"
    )
    
@router.get("/me")
async def me(request: Request):
    return request.session.get("user")
