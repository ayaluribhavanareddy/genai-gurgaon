from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    institution = Column(String(100))
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True)

    # ✅ Relationship
    user = relationship("User", back_populates="profile")


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    purpose = Column(String, nullable=False)  # e.g. "upload", "download", "feedback"
    credited = Column(Integer, default=0)
    debited = Column(Integer, default=0)
    balance = Column(Integer, default=0)
    timestamp = Column(DateTime, default=datetime.utcnow)

    # ✅ Relationship
    user = relationship("User", back_populates="transactions")
