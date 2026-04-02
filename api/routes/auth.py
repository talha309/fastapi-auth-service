from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.user import UserCreate, UserLogin, UserResponse, Token
from db.models.user import User
from core.security import hashed_password, verify_password, create_token
from db.database import get_db

auth_router = APIRouter()

@auth_router.post("/signup", response_model = UserResponse)
def create_auth(user: UserCreate, db: Session = Depends(get_db)):
    try:
        hashed = hashed_password(user.password)
        new_user = User(email = user.email, password = hashed, role = "user")
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except Exception as e:
        db.rollback()
        print(f"DEBUG: signup error: {e}")
        raise HTTPException(
            status_code=400,
            detail="User already exists or registration failed."
        )
    return new_user

@auth_router.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials."
        )
    token = create_token({"sub": db_user.email, "role": db_user.role})
    return {"access_token": token, "token_type": "bearer"}
