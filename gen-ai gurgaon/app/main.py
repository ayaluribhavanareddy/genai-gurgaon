from fastapi import FastAPI
from app.router import auth, profile, admin, papers, embeddings, chat  

app = FastAPI()

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(admin.router)
app.include_router(papers.router)
app.include_router(embeddings.router)
app.include_router(chat.router)  
