from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from jose import jwt

from app.models import auth as models
from app.schemas import auth as schemas
from app.utils.hashing import hash_password, verify_password
from app.utils.dependencies import SECRET_KEY, ALGORITHM
from app.utils.jwt_handler import create_access_token 
from app.service.profile import log_transaction


# ✅ Register New User
def register_user(db: Session, user: schemas.UserRegister):
    if db.query(models.User).filter(
        (models.User.username == user.username) | (models.User.email == user.email)
    ).first():
        raise HTTPException(status_code=409, detail="Username or email already exists")

    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),  # store hashed password
        role="user",
        points=0
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# ✅ Login and Reward Points
def login_user(db: Session, creds: schemas.UserLogin):
    user = db.query(models.User).filter(models.User.username == creds.username).first()
    if not user or not verify_password(creds.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Add Daily Login Bonus (once per 24 hours)
    now = datetime.utcnow()
    if not user.last_login or (now - user.last_login) >= timedelta(hours=24):
        log_transaction(db, user.id, purpose="Daily Login Bonus", credited=10)
        user.last_login = now
        db.commit()

    # Generate JWT Token
    token = create_access_token({"sub": str(user.id), "role": user.role})
    return {"access_token": token, "token_type": "bearer"}


# ✅ Forgot Password (Mock)
def forgot_password(db: Session, email: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"msg": "Password reset link sent to email"}  # mocked response


# ✅ Reset Password
def reset_password(db: Session, data: schemas.ResetPassword):
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.password = hash_password(data.new_password)
    db.commit()
    return {"msg": "Password reset successful"}
