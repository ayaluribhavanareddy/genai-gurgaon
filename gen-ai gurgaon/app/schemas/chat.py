from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    query: str
    top_k: int = 5

class ChatResponse(BaseModel):
    answer: str
    sources: List[dict]
    remaining_points: int
