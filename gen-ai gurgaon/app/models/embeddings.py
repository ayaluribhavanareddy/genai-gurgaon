from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector  # ✅ use pgvector's Vector type
from app.database import Base


class Embedding(Base):
    __tablename__ = "embeddings"

    id = Column(Integer, primary_key=True, index=True)
    paper_id = Column(Integer, ForeignKey("research_papers.id", ondelete="CASCADE"))
    chunk_id = Column(Integer, nullable=False)
    text = Column(Text, nullable=False)
    vector = Column(Vector(384))  # ✅ pgvector type for embeddings

    # Relationships
    paper = relationship("ResearchPaper", back_populates="embeddings")
