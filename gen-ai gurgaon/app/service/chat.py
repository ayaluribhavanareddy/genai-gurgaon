from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import papers as paper_models, embeddings as embedding_models, auth as auth_models
from app.service.profile import log_transaction
from sentence_transformers import SentenceTransformer
import numpy as np

# Load embeddings model once
model = SentenceTransformer("all-MiniLM-L6-v2")


# ✅ Create embeddings for a paper
def create_embeddings_for_paper(db: Session, paper_id: int):
    paper = db.query(paper_models.ResearchPaper).filter(paper_models.ResearchPaper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    # Clean old embeddings
    db.query(embedding_models.Embedding).filter(embedding_models.Embedding.paper_id == paper_id).delete()

    # Simple chunking (split abstract + title for demo)
    chunks = []
    if paper.title:
        chunks.append(paper.title)
    if paper.abstract:
        chunks.extend(paper.abstract.split(". "))

    # Generate embeddings
    for i, chunk in enumerate(chunks):
        vector = model.encode(chunk).tolist()
        emb = embedding_models.Embedding(
            paper_id=paper.id,
            chunk_id=i,
            text=chunk,
            vector=np.array(vector),
        )
        db.add(emb)

    db.commit()
    return {"message": f"Embeddings created for paper {paper.id}", "chunks": len(chunks)}


# ✅ Chat with a paper
def chat_with_paper(db: Session, user_id: int, paper_id: int, query: str):
    user = db.query(auth_models.User).filter(auth_models.User.id == user_id).first()
    if not user:
        return {"error": "User not found"}

    # Check points
    if user.points < 2:
        return {"error": "Not enough points"}

    # Deduct 2 points
    log_transaction(db, user.id, purpose="chat", debited=2)
    db.commit()

    # Get embeddings
    query_vector = model.encode(query).tolist()
    rows = db.query(embedding_models.Embedding).filter(embedding_models.Embedding.paper_id == paper_id).all()
    if not rows:
        return {"error": "No embeddings found for this paper. Please re-embed."}

    # Compute similarity
    sims = []
    for row in rows:
        sim = np.dot(query_vector, row.vector) / (np.linalg.norm(query_vector) * np.linalg.norm(row.vector))
        sims.append((sim, row))

    sims.sort(reverse=True, key=lambda x: x[0])
    top_chunks = [row for _, row in sims[:3]]

    # Simple answer = concatenation of top chunks
    answer = " ".join([c.text for c in top_chunks])

    return {
        "answer": answer,
        "sources": [{"chunk_id": c.chunk_id, "text": c.text} for c in top_chunks],
        "remaining_points": user.points,
    }
