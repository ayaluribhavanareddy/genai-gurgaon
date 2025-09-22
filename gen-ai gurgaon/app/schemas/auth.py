from pydantic import BaseModel, EmailStr, constr
from typing import Optional, Annotated
from datetime import datetime

# -------------------------
# Type annotations
# -------------------------
PasswordStr = Annotated[str, constr(min_length=8)]

# -------------------------
# Auth-related models
# -------------------------
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: PasswordStr

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ForgotPassword(BaseModel):
    email: EmailStr

class ResetPassword(BaseModel):
    email: EmailStr
    new_password: PasswordStr

# -------------------------
# User output model
# -------------------------
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str                # ✅ included role
    points: int
    last_login: Optional[datetime] = None

    class Config:
        orm_mode = True
