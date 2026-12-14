import os
import jwt

from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from .database import get_db
from .models import User


# Read the secret key from the environment
SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not configured")


ALGORITHM = "HS256"
TOKEN_EXPIRY = 30

password_hasher = PasswordHash.recommended()

security = HTTPBearer(auto_error=False)


# Hash the password before saving it
def hash_password(password: str):

    return password_hasher.hash(password)


# Check if the entered password is correct
def verify_password(password: str, stored_hash: str):

    return password_hasher.verify(
        password,
        stored_hash
    )


# Create an authentication token for the user
def create_access_token(user_id: int):

    expiry = datetime.now(timezone.utc) + timedelta(
        minutes=TOKEN_EXPIRY
    )

    token_data = {
        "sub": str(user_id),
        "exp": expiry
    }

    token = jwt.encode(
        token_data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# Check the token and return the logged-in user
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    error = HTTPException(
        status_code=401,
        detail="Invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise error

    try:

        token = credentials.credentials

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["sub", "exp"]}
        )

        user_id = int(payload["sub"])

    except (jwt.InvalidTokenError, ValueError, TypeError):

        raise error

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise error

    return user