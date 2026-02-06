from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from jose import jwt
from app.schemas.user import RegisterSchema, LoginSchema, ResetPasswordSchema
from app.models.user import User
from app.utils.deps import get_db
from app.auth.password import hash_password, verify_password
from app.auth.jwt import create_access_token, SECRET_KEY, ALGORITHM

router = APIRouter()

@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):
    # return data
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(400, "Email already exists")
    user = User(
        email=data.email,
        password=hash_password(data.password)
    )
    db.add(user)
    db.commit()
    return {"message": "Registered successfully"}

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({"sub": user.email})
    return {"access_token": token}

@router.post("/forgot-password")
def forgot_password(email: str):
    token = create_access_token({"email": email}, minutes=15)
    reset_link = f"http://localhost:5173/reset-password/{token}"
    print("RESET LINK:", reset_link)
    return {"message": "Reset link sent"}

@router.post("/reset-password")
def reset_password(data: ResetPasswordSchema, db: Session = Depends(get_db)):
    payload = jwt.decode(data.token, SECRET_KEY, algorithms=[ALGORITHM])
    user = db.query(User).filter(User.email == payload["email"]).first()
    user.password = hash_password(data.password)
    db.commit()
    return {"message": "Password reset successful"}
