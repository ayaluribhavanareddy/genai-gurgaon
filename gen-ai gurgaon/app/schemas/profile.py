from pydantic import BaseModel, constr
from typing import Optional, List

# Optional: interests can be a list of strings or a single string
class UserUpdate(BaseModel):
    username: Optional[str]
    email: Optional[str]
    interests: Optional[List[str]]  # store as list of strings
    # Add any other fields you want users to update
    # Example: role cannot be updated by normal users
    # role: Optional[str]  # Do NOT include here, handled by admin

    class Config:
        orm_mode = True


class TransactionOut(BaseModel):
    id: int
    purpose: str
    credited: int
    debited: int
    balance: int
    timestamp: Optional[str]

    class Config:
        orm_mode = True


class ProfileOut(BaseModel):
    id: int
    username: str
    email: str
    role: str
    points: int
    interests: Optional[List[str]]
    contributions: Optional[List[dict]] = []
    transactions: Optional[List[TransactionOut]] = []

    class Config:
        orm_mode = True
