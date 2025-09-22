from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class PaperUpload(BaseModel):
    title: str
    abstract: Optional[str] = None
    publication_date: date = Field(..., description="Date in YYYY-MM-DD format")
    journal: Optional[str] = None
    keywords: Optional[str] = None
    citations: Optional[int] = 0
    license: Optional[str] = None


class PaperOut(BaseModel):
    id: int
    title: str
    abstract: Optional[str]
    publication_date: Optional[date]
    journal: Optional[str]
    keywords: Optional[str]
    citations: Optional[int]
    license: Optional[str]
    author_id: int

    class Config:
        from_attributes = True   # ✅ Fix for Pydantic v2


class FeedbackCreate(BaseModel):
    content: str


class FeedbackOut(BaseModel):
    id: int
    paper_id: int
    user_id: int
    content: str

    class Config:
        from_attributes = True


class DownloadOut(BaseModel):
    paper_id: int
    user_id: int
    message: str
    remaining_points: int
