from pydantic import BaseModel
from typing import Dict, List, Optional, Any
from datetime import datetime

class Entity(BaseModel):
    name: str
    source_text: str
    page: Optional[int] = None
    offsets: Optional[List[int]] = None

class MedicineEntity(Entity):
    dose: Optional[str] = None
    unit: Optional[str] = None
    route: Optional[str] = None
    frequency: Optional[str] = None
    duration: Optional[str] = None

class ReceiptEntity(BaseModel):
    merchant: Optional[str] = None
    date: Optional[str] = None
    items: List[Dict[str, Any]] = []
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total: Optional[float] = None

class LawEntity(BaseModel):
    parties: List[str] = []
    effective_date: Optional[str] = None
    key_clauses: List[Dict[str, Any]] = []
    risks: List[str] = []

class RecipeEntity(BaseModel):
    ingredients: List[str] = []
    steps: List[str] = []
    servings: Optional[int] = None
    time: Optional[str] = None

class GenericEntity(BaseModel):
    caption: str
    objects: List[str] = []

class AnalysisResponse(BaseModel):
    file_id: str
    filename: str
    domain: str  # predicted domain
    summary: Optional[str] = None
    entities: Dict[str, List[Any]]  # medicines, receipts, clauses, ingredients, generic
    ocr_text: Optional[str] = None
    captions: List[str] = []
    object_detections: List[str] = []
    llm_response: Optional[Dict[str, Any]] = None
    confidence: Optional[float] = None  # 0.0-1.0
    created_at: datetime