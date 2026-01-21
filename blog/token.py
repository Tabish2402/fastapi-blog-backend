from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from .schemas import TokenData

SECRET_KEY = "281c5bd434edea4a2f51a2a2b60fb7297529394364d1b94e5ed6211bccd5cafe"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        user_id = payload.get("id")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email, id=user_id)
        return token_data
    except JWTError:
        raise credentials_exception
       
