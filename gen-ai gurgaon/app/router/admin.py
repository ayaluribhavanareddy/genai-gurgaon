from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models.auth import User
from app.schemas.auth import UserOut
from app.utils.dependencies import admin_required
from app.service.profile import log_transaction

router = APIRouter(prefix="/admin", tags=["Admin"])


# ✅ List all users with pagination
@router.get("/users", response_model=List[UserOut])
def list_users(
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1),
):
    users = db.query(User).offset(skip).limit(limit).all()
    return users


# ✅ Get specific user profile by user_id
@router.get("/users/{user_id}", response_model=UserOut)
def get_user_profile(user_id: int, db: Session = Depends(get_db), admin: User = Depends(admin_required)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# ✅ Update user role
@router.put("/users/{user_id}/role", response_model=UserOut)
def update_user_role(
    user_id: int,
    role: str,
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    if role not in ["Member", "Researcher", "Admin"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.role = role
    db.commit()
    db.refresh(user)
    return user


# ✅ Add points to user
@router.put("/add-points-to-user/{user_id}", response_model=UserOut)
def add_points_to_user(
    user_id: int,
    points: int,
    db: Session = Depends(get_db),
    admin: User = Depends(admin_required)
):
    if points <= 0:
        raise HTTPException(status_code=400, detail="Points must be a positive integer")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Log transaction and update points
    log_transaction(db, user_id, purpose="Admin Added Points", credited=points)

    return user
