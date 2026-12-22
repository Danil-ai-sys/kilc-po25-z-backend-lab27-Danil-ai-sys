from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.security import AdminUser, check_password, create_access_token, get_current_user, hash_password
from app.database import get_db
from app.models import User
from app.schemas import RoleIn, UserIn, UserOut

router = APIRouter(tags=["users"])


@router.post("/users", status_code=201, response_model=UserOut)
def register(body: UserIn, db: Session = Depends(get_db)):
    user = User(
        name=body.name,
        password_hash=hash_password(body.password),
        display_name=body.display_name or body.name,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/auth/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.name == form.username))
    if user is None or not check_password(form.password, user.password_hash):
        raise HTTPException(401, "Wrong name or password", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": create_access_token(user.name), "token_type": "bearer"}


@router.get("/users/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user


@router.get("/users", response_model=list[UserOut])
def list_users(admin: AdminUser, db: Session = Depends(get_db)):
    return db.scalars(select(User).order_by(User.id)).all()


@router.patch("/users/{user_id}/role", response_model=UserOut)
def set_role(user_id: int, payload: RoleIn, admin: AdminUser, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(404, f"User {user_id} not found")
    user.role = payload.role
    db.commit()
    db.refresh(user)
    return user
