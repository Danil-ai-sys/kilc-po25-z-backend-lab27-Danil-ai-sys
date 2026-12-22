from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import User

ALGORITHM = "HS256"

passwords = PasswordHash.recommended()
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/token")


def hash_password(password: str) -> str:
    return passwords.hash(password)


def check_password(password: str, password_hash: str) -> bool:
    return passwords.verify(password, password_hash)


def create_access_token(name: str) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_minutes)
    return jwt.encode({"sub": name, "exp": expires}, settings.secret_key, algorithm=ALGORITHM)


def user_from_token(db: Session, token: str) -> User | None:
    """The user a token belongs to, or None if the token is bad, expired or the user is gone."""
    try:
        name = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM]).get("sub")
    except jwt.PyJWTError:
        return None
    if not name:
        return None
    return db.scalar(select(User).where(User.name == name))


def get_current_user(token: str = Depends(oauth2), db: Session = Depends(get_db)) -> User:
    user = user_from_token(db, token)
    if user is None:
        raise HTTPException(401, "Invalid token", headers={"WWW-Authenticate": "Bearer"})
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_admin(user: CurrentUser) -> User:
    if user.role != "admin":
        raise HTTPException(403, "Admins only")
    return user


AdminUser = Annotated[User, Depends(require_admin)]
