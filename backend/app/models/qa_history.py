from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime
from .user import PyObjectId

class QAHistory(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    file_id: str
    question: str
    answer: str
    sources: Optional[List[Dict[str, Any]]] = None  # Source citations
    confidence: Optional[str] = None  # Confidence score
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {PyObjectId: str}