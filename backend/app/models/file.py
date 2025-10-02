from enum import Enum
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator

class FileStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    ERROR = "error"

class File(BaseModel):
    """File model for database records."""
    id: str = Field(description="Unique file identifier")
    filename: str = Field(description="Original filename")
    content_type: str = Field(description="MIME type of the file")
    file_type: str = Field(description="Internal file type category (image/pdf/docx/txt)")
    size: int = Field(description="File size in bytes")
    storage_path: str = Field(description="Storage path in S3/MinIO")
    url: str = Field(description="Public URL to access the file")
    domain_hint: Optional[str] = Field(None, description="Optional domain hint for analysis")
    status: FileStatus = Field(default=FileStatus.PENDING, description="Processing status")
    error: Optional[str] = Field(None, description="Error message if processing failed")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("created_at", "updated_at", mode="before")
    @classmethod
    def ensure_timezone(cls, v: datetime) -> datetime:
        """Ensure timestamps are timezone-aware."""
        if v is not None and v.tzinfo is None:
            return v.replace(tzinfo=timezone.utc)
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "filename": "document.pdf",
                "content_type": "application/pdf",
                "file_type": "pdf",
                "size": 1024,
                "storage_path": "123e4567/document.pdf",
                "url": "http://localhost:9000/documents/123e4567/document.pdf",
                "domain_hint": "legal",
                "status": "pending",
                "metadata": {}
            }
        }