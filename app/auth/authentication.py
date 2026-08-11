# pip install "pwdlib[argon2]" PyJWT python-multipart
from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from app.config import Secret_key
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

password_hash = PasswordHash.recommended()

def hash_password(password: str):
    return password_hash.hash(password)

# Need to understand this comcept:
def verify_password(password: str, hashed_password: str): # Used for login
    return password_hash.verify(password, hashed_password)

def create_access_token(user_id: int):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub":str(user_id),
        "exp":expire
    }

    return jwt.encode(
        payload, Secret_key, ALGORITHM
    )


oAuth2Scheme = OAuth2PasswordBearer(
    tokenUrl = "/users/oauth-login"
)

def get_current_user(token: str = Depends(oAuth2Scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(
            token,
            Secret_key,
            ALGORITHM
        )
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Inavalid Token"
            )
        user_id = int(user_id)

    except (ValueError, InvalidTokenError):
        raise HTTPException(
            status_code=401,
            detail="Inavalid Token"
        )

    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return user