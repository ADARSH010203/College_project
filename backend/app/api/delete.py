from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.db import get_database
from app.core.storage import storage
from app.schemas.delete import DeleteRequest, DeleteResponse

router = APIRouter()

@router.post("/", response_model=DeleteResponse)
async def delete_file(request: DeleteRequest):
    """Delete a file and all associated data."""
    db: AsyncIOMotorDatabase = get_database()
    
    # Verify file exists
    file_doc = await db.files.find_one({"id": request.file_id})
    if not file_doc:
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        # Delete file from storage
        storage.delete_file(file_doc["storage_path"])
        
        # Delete associated records from database
        await db.files.delete_one({"id": request.file_id})
        await db.analysis_results.delete_one({"file_id": request.file_id})
        await db.task_logs.delete_many({"file_id": request.file_id})
        await db.qa_history.delete_many({"file_id": request.file_id})
        
        # TODO: Remove embeddings from ChromaDB if used
        
        return DeleteResponse(success=True)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to delete file: {str(e)}"
        )