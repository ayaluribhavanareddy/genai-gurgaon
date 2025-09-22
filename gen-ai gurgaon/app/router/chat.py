from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.service.chat import chat_with_paper
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/{paper_id}")
def chat_endpoint(paper_id: int, query: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    result = chat_with_paper(db, user.id, paper_id, query["query"])
    if "error" in result:
        raise HTTPException(status_code=402 if "points" in result["error"] else 404, detail=result["error"])
    return result
