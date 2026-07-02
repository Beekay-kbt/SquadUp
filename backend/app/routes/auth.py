from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin

from app.auth.security import(
    hash_password,
    verify_password,
    create_token
)


router = APIRouter ()

def get_db():

    db = SessionLocal()

    try:
        yield db


    finally:
        db.close()


@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    return {
        "message": "Account created",
        "user": new_user.email
    }



@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing = (
        db.query(User)
        .filter(
            User.email == user.email
        )
        .first()
    )


    if not existing:
        return {
            "error": "Wrong password"
        }


    token = create_token(
        {
            "user_id": existing.id
        }
    )


    return {
        "access_token": token
    }