# app/service/embeddings.py
from sqlalchemy.orm import Session
from app.models.embeddings import Embedding

def store_embedding(db: Session, text: str, vector: list[float]):
    emb = Embedding(text=text, embedding=vector)
    db.add(emb)
    db.commit()
    db.refresh(emb)
    return emb

def search_embeddings(db: Session, query_vector: list[float], limit: int = 5):
    return db.query(Embedding).order_by(Embedding.embedding.l2_distance(query_vector)).limit(limit).all()
