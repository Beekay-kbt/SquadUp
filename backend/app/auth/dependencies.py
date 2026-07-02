from fastapi import Header, HTTPException
from jose import jwt

from app.auth.security import (
    SECRET_KEY,
    ALGORITHM
)

def get_current_user(
    token: str = Header(...)
):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user.id")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return user_id

    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )