from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class QARequest(BaseModel):
    file_id: str
    question: str
    top_k: Optional[int] = 5

class Source(BaseModel):
    page: Optional[int] = None
    snippet: str
    chunk_id: str

class QAResponse(BaseModel):
    answer: str
    sources: List[Source] = []
    confidence: Optional[float] = None