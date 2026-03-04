from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from models.user import User
from schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/user" , tags=["User"])

@router.post("/" , response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    user = User(email=user_data.email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user