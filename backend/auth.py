import hashlib
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "SECRET123"
ALGORITHM = "HS256"

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash_password(password: str):
#     return pwd_context.hash(password)

# def verify_password(password, hashed):
#     return pwd_context.verify(password, hashed)
# pwd_context = CryptContext(
#     schemes=["argon2"],
#     deprecated="auto"
# )

# def hash_password(password: str) -> str:
#     # Pre-hash to avoid bcrypt 72-byte limit
#     sha256 = hashlib.sha256(password.encode("utf-8")).hexdigest()
#     return pwd_context.hash(sha256)

# def verify_password(password: str, hashed_password: str) -> bool:
#     sha256 = hashlib.sha256(password.encode("utf-8")).hexdigest()
#     return pwd_context.verify(sha256, hashed_password)

import hashlib
from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str) -> str:
    """
    Pre-hash password with SHA-256 to avoid bcrypt 72-byte limit
    """
    sha256 = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return pwd_context.hash(sha256)

def verify_password(password: str, hashed_password: str) -> bool:
    sha256 = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return pwd_context.verify(sha256, hashed_password)

def create_token(data: dict, expires_minutes=30):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
