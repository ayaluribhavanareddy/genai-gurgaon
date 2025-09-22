from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class ResearchPaper(Base):
    __tablename__ = "research_papers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    abstract = Column(Text)
    publication_date = Column(Date, nullable=False)
    journal = Column(String)
    keywords = Column(String)
    citations = Column(Integer, default=0)
    license = Column(String)

    # ✅ Foreign key to users table
    author_id = Column(Integer, ForeignKey("users.id"))

    # ✅ Relationship back to User
    author = relationship("User", back_populates="papers")
