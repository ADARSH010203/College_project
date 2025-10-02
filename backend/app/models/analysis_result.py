from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime
from bson import ObjectId  # pyright: ignore[reportMissingImports]

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, str):
            return ObjectId(v)
        return v

class AnalysisResult(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    file_id: str
    domain: str  # Recipe, Medicine, Receipt, Law, General
    summary: Optional[str] = None
    entities: Optional[Dict[str, List[Any]]] = None  # Structured entities by domain
    ocr_text: Optional[str] = None  # Full extracted text
    captions: Optional[List[str]] = None  # Image captions
    object_detections: Optional[List[str]] = None  # Object detections
    llm_response: Optional[Dict[str, Any]] = None  # JSON output from LLM
    confidence: Optional[float] = None  # Confidence score 0.0-1.0
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}