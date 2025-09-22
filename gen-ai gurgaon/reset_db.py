from sqlalchemy import text
from app.database import engine, Base
from app.models import auth, profile, papers, embeddings

print("Ensuring pgvector extension is enabled...")
with engine.connect() as conn:
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    # ✅ Drop everything and recreate schema
    conn.execute(text("DROP SCHEMA public CASCADE"))
    conn.execute(text("CREATE SCHEMA public"))
    conn.commit()

print("Creating tables...")
Base.metadata.create_all(bind=engine)

print("🎉 Database reset complete (no default data, only tables created)!")
