from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import auth as auth_models
from app.models import profile as profile_models
from app.schemas import profile as profile_schemas


# ✅ Log Transaction (works for login bonus & admin points)
def log_transaction(
    db: Session,
    user_id: int,
    purpose: str,
    credited: int = 0,
    debited: int = 0
):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Update points
    user.points += credited
    user.points -= debited
    if user.points < 0:
        user.points = 0

    transaction = profile_models.Transaction(
        user_id=user_id,
        purpose=purpose,
        credited=credited,
        debited=debited,
        balance=user.points
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


# ✅ Get User Profile (includes points, interests, contributions, transactions)
def get_profile(db: Session, user_id: int):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    profile = {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role,
        "points": user.points,
        "interests": getattr(user, "interests", None),
        "contributions": [
            {"id": paper.id, "title": paper.title, "abstract": paper.abstract}
            for paper in user.research_papers
        ] if user.role == "researcher" else [],
        "transactions": [
            {
                "id": t.id,
                "purpose": t.purpose,
                "credited": t.credited,
                "debited": t.debited,
                "balance": t.balance,
                "timestamp": t.timestamp
            } for t in user.transactions
        ]
    }

    return profile


# ✅ Update Profile
def update_profile(db: Session, user_id: int, data: profile_schemas.UserUpdate):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user


# ✅ Get Points Balance
def get_points_balance(db: Session, user_id: int):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user.id, "points": user.points}


# ✅ Get Transaction History
def get_transactions(db: Session, user_id: int):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    transactions = db.query(profile_models.Transaction).filter(
        profile_models.Transaction.user_id == user_id
    ).order_by(profile_models.Transaction.timestamp.desc()).all()

    return [
        {
            "id": t.id,
            "purpose": t.purpose,
            "credited": t.credited,
            "debited": t.debited,
            "balance": t.balance,
            "timestamp": t.timestamp
        }
        for t in transactions
    ]
