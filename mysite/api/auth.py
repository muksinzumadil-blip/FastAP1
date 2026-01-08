from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional
from passlib.context import CryptContext
from jose import jwt
from fastapi.security import OAuth2PasswordBearer
from mysite.database.db import SessionLocal
from mysite.database.models import UserProfile, RefreshToken
from mysite.database.schema import (
    UserProfileInputSchema,
    UserLoginSchema
)
from mysite.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_LIFETIME,
    REFRESH_TOKEN_LIFETIME
)


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

auth_router = APIRouter(prefix="/auth", tags=["Auth"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_LIFETIME)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    return create_access_token(
        data,
        expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME)
    )

@auth_router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserProfileInputSchema, db: Session = Depends(get_db)):

    if db.query(UserProfile).filter(UserProfile.username == user.username).first():
        raise HTTPException(status_code=400, detail="username бар экен")

    if db.query(UserProfile).filter(UserProfile.email == user.email).first():
        raise HTTPException(status_code=400, detail="email бар экен")

    new_user = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        age=user.age,
        phone_number=user.phone_number,
        password=get_password_hash(user.password),
        created_date=datetime.utcnow()
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Сиз ийгиликтүү регистрация болдунуз"}


@auth_router.post("/login")
def login(user: UserLoginSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(
        UserProfile.username == user.username
    ).first()
    if not user_db or not verify_password(user.password, user_db.password):
        raise HTTPException(status_code=401, detail="Маалымат туура эмес")

    access_token = create_access_token({"sub": user_db.username})
    refresh_token = create_refresh_token({"sub": user_db.username})

    token_db = RefreshToken(
        user_id=user_db.id,
        token=refresh_token
    )

    db.add(token_db)
    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@auth_router.post("/logout")
def logout(refresh_token: str, db: Session = Depends(get_db)):

    token_db = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token
    ).first()

    if not token_db:
        raise HTTPException(status_code=401, detail="Токен табылган жок")

    db.delete(token_db)
    db.commit()

    return {"message": "Сиз аккаунттан чыктыңыз"}


@auth_router.post("/refresh")
async def refresh(refresh_token: str, db: Session = Depends(get_db)):
    state_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not state_token:
        raise HTTPException(status_code=401,detail='Маалымат туура эмес')

    access_token = create_access_token({"sub": state_token.id})

    return {'access_token': access_token, 'token_type': 'bearer'}
