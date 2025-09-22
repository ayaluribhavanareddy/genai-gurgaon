# app/router/embeddings.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.service import embeddings as service

router = APIRouter(prefix="/embeddings", tags=["Embeddings"])

@router.post("/")
def add_embedding(text: str, vector: list[float], db: Session = Depends(get_db)):
    return service.store_embedding(db, text, vector)

@router.post("/search")
def search_embeddings(query_vector: list[float], db: Session = Depends(get_db)):
    return service.search_embeddings(db, query_vector)
