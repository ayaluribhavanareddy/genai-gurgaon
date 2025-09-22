from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import auth as schemas
from app.service import auth as service
from app.models import auth as models
from app.utils.dependencies import get_current_user   # ✅ FIXED IMPORT

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserRegister, db: Session = Depends(get_db)):
    return service.register_user(db, user)

@router.post("/login", response_model=schemas.Token)
def login(creds: schemas.UserLogin, db: Session = Depends(get_db)):
    return service.login_user(db, creds)

@router.post("/forgot-password")
def forgot_password(req: schemas.ForgotPassword, db: Session = Depends(get_db)):
    return service.forgot_password(db, req.email)

@router.post("/reset-password")
def reset_password(req: schemas.ResetPassword, db: Session = Depends(get_db)):
    return service.reset_password(db, req)

@router.get("/me", response_model=schemas.UserOut)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user
