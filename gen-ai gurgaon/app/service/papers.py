from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile
from datetime import date
from app.models import papers as paper_models
from app.models import auth as auth_models
from app.schemas import papers as schemas
from app.service.profile import log_transaction


# ✅ List all papers
def list_papers(db: Session, skip: int = 0, limit: int = 10):
    return db.query(paper_models.ResearchPaper).offset(skip).limit(limit).all()


# ✅ Get one paper
def get_paper(db: Session, paper_id: int):
    paper = db.query(paper_models.ResearchPaper).filter(paper_models.ResearchPaper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    return paper


# ✅ Upload Research Paper
def upload_paper(db: Session, current_user: auth_models.User, data: schemas.PaperUpload, file: UploadFile):
    if current_user.role not in ["researcher", "admin"]:
        raise HTTPException(status_code=403, detail="Only researchers or admins can upload papers")

    if data.publication_date > date.today():
        raise HTTPException(status_code=400, detail="Publication date cannot be in the future")

    paper = paper_models.ResearchPaper(
        title=data.title,
        abstract=data.abstract,
        publication_date=data.publication_date,
        journal=data.journal,
        keywords=data.keywords,
        citations=data.citations,
        license=data.license,
        author_id=current_user.id,
    )
    db.add(paper)
    db.commit()
    db.refresh(paper)

    if current_user.role == "researcher":
        log_transaction(db, current_user.id, purpose="earned", credited=100)

    return paper


# ✅ Add Feedback
def add_feedback(db: Session, paper_id: int, current_user: auth_models.User, data: schemas.FeedbackCreate):
    paper = db.query(paper_models.ResearchPaper).filter(paper_models.ResearchPaper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    feedback = paper_models.Feedback(
        paper_id=paper.id,
        user_id=current_user.id,
        content=data.content,
    )
    db.add(feedback)

    # Reward 5 points for feedback
    log_transaction(db, current_user.id, purpose="feedback", credited=5)

    db.commit()
    db.refresh(feedback)
    return feedback


# ✅ Download Paper
def download_paper(db: Session, paper_id: int, current_user: auth_models.User):
    paper = db.query(paper_models.ResearchPaper).filter(paper_models.ResearchPaper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    if current_user.points < 10:
        raise HTTPException(status_code=402, detail="Insufficient points to download")

    # Deduct 10 points
    log_transaction(db, current_user.id, purpose="download", debited=10)

    db.commit()
    return {
        "paper_id": paper.id,
        "user_id": current_user.id,
        "message": f"Successfully downloaded {paper.title}",
        "remaining_points": current_user.points
    }
