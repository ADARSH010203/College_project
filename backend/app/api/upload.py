import os
from datetime import datetime
import uuid
from typing import Optional

from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.db import get_database
from app.core.storage import storage
from app.core.config import settings
from app.schemas.upload import UploadResponse
from app.models.file import FileStatus
from app.workers.tasks import analyze_file

router = APIRouter()

def validate_file_type(content_type: str) -> None:
    """Validate if the file type is allowed."""
    if content_type not in settings.ALLOWED_FILE_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {content_type} not allowed. Allowed types: {settings.ALLOWED_FILE_TYPES}"
        )

def get_file_type(content_type: str) -> str:
    """Get the internal file type category."""
    if content_type.startswith("image/"):
        return "image"
    elif content_type == "application/pdf":
        return "pdf"
    elif content_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return "docx"
    elif content_type == "text/plain":
        return "txt"
    else:
        return "unknown"

@router.post("/", response_model=UploadResponse)
async def upload_file(
    file: UploadFile = File(...),
    domain_hint: Optional[str] = Form(None)
) -> UploadResponse:
    """Upload a file for analysis."""
    # Validate file type
    validate_file_type(file.content_type)
    
    # Check file size
    file.file.seek(0, 2)  # Seek to end
    size = file.file.tell()
    if size > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Maximum size is {settings.MAX_UPLOAD_SIZE / (1024*1024)}MB"
        )
    file.file.seek(0)  # Reset to beginning
    
    # Generate IDs
    file_id = str(uuid.uuid4())
    task_id = str(uuid.uuid4())
    
    # Upload file to storage
    try:
        object_name = f"{file_id}/{file.filename}"
        file_url = await storage.upload_file_stream(file, object_name)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to upload file: {str(e)}"
        )
    
    # Create file record in database
    db = get_database()
    file_doc = {
        "id": file_id,
        "filename": file.filename,
        "content_type": file.content_type,
        "file_type": get_file_type(file.content_type),
        "size": size,
        "storage_path": object_name,
        "url": file_url,
        "domain_hint": domain_hint,
        "status": FileStatus.PENDING,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    try:
        await db.files.insert_one(file_doc)
    except Exception as e:
        # Cleanup storage if database insert fails
        try:
            await storage.delete_file(object_name)
        except:
            pass
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create file record: {str(e)}"
        )
    
    # Queue analysis task
    try:
        analyze_file.delay(file_id=file_id, task_id=task_id)
    except Exception as e:
        # Update file status to error
        await db.files.update_one(
            {"id": file_id},
            {"$set": {"status": FileStatus.ERROR, "error": str(e)}}
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to queue analysis task: {str(e)}"
        )
    
    return UploadResponse(
        task_id=task_id,
        file_id=file_id,
        status="queued"
    )