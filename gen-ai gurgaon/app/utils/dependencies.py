# app/utils/dependencies.py
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.auth import User
from app.config import SECRET_KEY, ALGORITHM

security = HTTPBearer()  # expects a Bearer token

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get('sub')  # Use id from token
        if not user_id:
            raise HTTPException(status_code=401, detail='Invalid token: no subject found')
    except JWTError as e:
        raise HTTPException(status_code=401, detail=f'Invalid token: {str(e)}')

    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(status_code=401, detail='Token valid but user does not exist')

    return user

# -------------------------------
# Role-based dependencies
# -------------------------------
def admin_required(user: User = Depends(get_current_user)):
    if user.role.lower() != "admin":  # normalize role to lowercase
        raise HTTPException(status_code=403, detail="Admins only")
    return user

def researcher_required(user: User = Depends(get_current_user)):
    if user.role.lower() not in ["researcher", "admin"]:
        raise HTTPException(status_code=403, detail="Researchers only")
    return user

def member_required(user: User = Depends(get_current_user)):
    if user.role.lower() not in ["member", "researcher", "admin"]:
        raise HTTPException(status_code=403, detail="Members only")
    return user
