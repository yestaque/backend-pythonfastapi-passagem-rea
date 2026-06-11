from fastapi import APIRouter
from sqlalchemy.orm import Session

from database import SessionLocal
from models import User
from schemas import UserCreate
from passlib.context import CryptContext


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

hashed_password = pwd_context.hash(user.password)

new_user = User(
    name=user.name,
    email=user.email,
    password=hashed_password
)

router = APIRouter()

@router.post("/users")
def create_user(user: UserCreate):

    db: Session = SessionLocal()

    new_user = User(
        name=user.name,
        email=user.email,
        password=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    db.close()

    return {
        "id": new_user.id,
        "name": new_user.name,
        "email": new_user.email
    }

@router.get("/users")
def get_users():

    db: Session = SessionLocal()

    users = db.query(User).all()

    db.close()

    return users

@router.get("/users/{id}")
def get_user(id: int):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.id == id
    ).first()

    db.close()

    return user

