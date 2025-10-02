from pydantic import BaseModel, Field
from typing import Optional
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

class TaskLog(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    file_id: str
    task_id: str
    status: str  # queued, processing, done, error
    progress: int = 0  # 0-100
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}