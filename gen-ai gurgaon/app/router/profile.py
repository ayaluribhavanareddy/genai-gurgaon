from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.dependencies import get_current_user
from app.service import profile as service
from app.schemas import profile as schemas
from app.models.auth import User

router = APIRouter(prefix="/users", tags=["User Profile"])


# ✅ Get Profile
@router.get("/{user_id}")
def get_profile(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.get_profile(db, user_id)


# ✅ Update Profile
@router.put("/{user_id}")
def update_profile(
    user_id: int,
    data: schemas.UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.update_profile(db, user_id, data)


# ✅ Get Points Balance
@router.get("/{user_id}/points")
def get_points_balance(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.get_points_balance(db, user_id)


# ✅ Get Transactions
@router.get("/{user_id}/points-usage")
def get_transactions(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.get_transactions(db, user_id)
