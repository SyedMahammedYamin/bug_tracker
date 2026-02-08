from app.config import SECRET_KEY, ALGORITHM
from datetime import datetime, timedelta,timezone
import jwt
from pwdlib import PasswordHash

password_hash=PasswordHash.recommended()
def hash_password(password: str):
    return password_hash.hash(password)

def verify_password(password, hashed):
    return password_hash.verify(password, hashed)

def create_access_token(data: dict, expires_delta: timedelta| None = None):
    to_encode= data.copy()
    if expires_delta:
        expire= datetime.now(timezone.utc)+ expires_delta
    else:
        expire=datetime.now(timezone.utc)+timedelta(minutes=15)
    to_encode.update({"exp":expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
    

