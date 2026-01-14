from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, User
from schemas import *
from auth import *
from email_utils import send_reset_email
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:5173",   # React (Vite)
    "http://localhost:8000",   # React (CRA)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # ❗ DO NOT use ["*"] with credentials
    allow_credentials=True,
    allow_methods=["*"],          # GET, POST, PUT, DELETE, OPTIONS
    allow_headers=["*"],          # Authorization, Content-Type
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(400, "Email already exists")

    new_user = User(
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    return {"message": "User registered successfully"}

@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_token({"sub": db_user.email})
    return {"access_token": token}

@app.post("/forgot-password")
def forgot_password(data: ForgotPassword, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(404, "User not found")

    token = create_token({"email": user.email}, expires_minutes=10)
    send_reset_email(user.email, token)
    return {"message": "Reset email sent"}

@app.post("/reset-password")
def reset_password(data: ResetPassword, db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(data.token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("email")
    except:
        raise HTTPException(400, "Invalid token")

    user = db.query(User).filter(User.email == email).first()
    user.password = hash_password(data.new_password)
    db.commit()
    return {"message": "Password reset successful"}

@app.post("/logout")
def logout():
    return {"message": "Logout handled on frontend (token removal)"}
