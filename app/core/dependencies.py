from fastapi import Depends, HTTPException, status
from typing import Annotated
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User
from app.database import get_db
from sqlalchemy.orm import Session
from app.config import SECRET_KEY, ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')
async def get_current_user(token: Annotated[str,Depends(oauth2_scheme)],
                           db : Annotated[Session, Depends(get_db)]):
    credential_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not valid credentials",
    )
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        role = payload.get("role")
        if username is None:
            raise credential_exception
    except InvalidTokenError:
        raise credential_exception
    user = db.query(User).filter(User.username == username).first()
    user.role = role   # attach role dynamically
    if not user:
        raise HTTPException(status_code = 401)
    return user 



