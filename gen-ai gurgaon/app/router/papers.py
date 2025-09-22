from fastapi import APIRouter, Depends, UploadFile, Form, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.dependencies import get_current_user
from app.models.auth import User
from app.schemas import papers as schemas
from app.service import papers as service
from app.service.chat import create_embeddings_for_paper

router = APIRouter(prefix="/papers", tags=["Research Papers"])


# ✅ List all papers
@router.get("/", response_model=list[schemas.PaperOut])
def list_papers(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return service.list_papers(db, skip, limit)


# ✅ Get single paper
@router.get("/{paper_id}", response_model=schemas.PaperOut)
def get_paper(paper_id: int, db: Session = Depends(get_db)):
    return service.get_paper(db, paper_id)


# ✅ Upload
@router.post("/upload", response_model=schemas.PaperOut)
def upload_paper(
    title: str = Form(...),
    abstract: str = Form(None),
    publication_date: str = Form(...),
    journal: str = Form(None),
    keywords: str = Form(None),
    citations: int = Form(0),
    license: str = Form(None),
    file: UploadFile = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    data = schemas.PaperUpload(
        title=title,
        abstract=abstract,
        publication_date=publication_date,
        journal=journal,
        keywords=keywords,
        citations=citations,
        license=license,
    )
    return service.upload_paper(db, current_user, data, file)


# ✅ Add Feedback
@router.put("/feedback/{paper_id}", response_model=schemas.FeedbackOut)
def add_feedback(
    paper_id: int,
    data: schemas.FeedbackCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.add_feedback(db, paper_id, current_user, data)


# ✅ Download
@router.post("/download/{paper_id}", response_model=schemas.DownloadOut)
def download_paper(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.download_paper(db, paper_id, current_user)


# ✅ Re-generate embeddings for a paper (manual trigger)
@router.post("/{paper_id}/embed")
def embed_paper(paper_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role not in ["admin", "researcher"]:
        raise HTTPException(status_code=403, detail="Only researchers or admins can trigger embeddings")
    return create_embeddings_for_paper(db, paper_id)
