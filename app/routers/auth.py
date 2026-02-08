from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from app.config import ACCESS_TOKEN_EXPIRE_MINUTES
from app.schemas.user import Usercreate, UserLogin
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
router=APIRouter(prefix="")
@router.post("/register")
def register(user: Usercreate, db: Annotated[Session ,Depends(get_db)]):
    if db.query(User).filter(User.username==user.username).first():
        raise HTTPException(status_code=400, detail="Username exists")
    new_user=User(
        username=user.username,
        email=user.email,
        password = hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    return {'message': f"{user.username} registered"}
@router.post("/auth/login")
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)]
):
    db_user = db.query(User).filter(
        User.username == form_data.username
    ).first()

    if not db_user or not verify_password(
        form_data.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
            {
        "sub": db_user.username,
        "role": db_user.role    # include role
    },
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
