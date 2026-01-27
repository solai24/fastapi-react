# from fastapi import APIRouter, Request, Depends
# from sqlalchemy.orm import Session
# from ..auth.google_oauth import oauth
# from ..models import User
# from ..deps import get_db
# from ..auth.jwt import create_access_token

# router = APIRouter()

# @router.get("/login")
# async def google_login(request: Request):
#     redirect_uri = "http://localhost:8000/auth/google/callback"
#     return await oauth.google.authorize_redirect(request, redirect_uri)

# @router.get("/callback")
# async def google_callback(request: Request, db: Session = Depends(get_db)):
#     token = await oauth.google.authorize_access_token(request)
#     userinfo = token["userinfo"]

#     user = db.query(User).filter(User.email == userinfo["email"]).first()
#     if not user:
#         user = User(email=userinfo["email"], is_google=True)
#         db.add(user)
#         db.commit()

#     jwt_token = create_access_token({"sub": user.email})
#     return {"access_token": jwt_token}


from fastapi import APIRouter, Request, Depends
from fastapi.responses import RedirectResponse
from app.auth.google_oauth import oauth
from sqlalchemy.orm import Session
from ..auth.google_oauth import oauth
from ..models import User
from ..deps import get_db
from ..auth.jwt import create_access_token
from app.core.config import FRONTEND_CALLBACK_URL

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/login/google")
async def google_login(request: Request):
    redirect_uri = request.url_for("google_callback")
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback/google", name="google_callback")
async def google_callback(request: Request, db: Session = Depends(get_db)):
    token = await oauth.google.authorize_access_token(request)
    userinfo = token.get("userinfo")

    # # store user in session
    # request.session["user"] = dict(user)

    # return {
    #     "message": "Google login successful",
    #     "user": user
    # }
    user = db.query(User).filter(User.email == userinfo["email"]).first()
    if not user:
        user = User(email=userinfo["email"], is_google=True)
        db.add(user)
        db.commit()

    jwt_token = create_access_token({"sub": user.email})


    # return {"access_token": jwt_token}

    return RedirectResponse(
        f"{FRONTEND_CALLBACK_URL}?token={jwt_token}"
    )
    

@router.get("/me")
async def me(request: Request):
    return request.session.get("user")
