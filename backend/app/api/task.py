from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.db import get_database
from app.schemas.task import TaskStatusResponse

router = APIRouter()

@router.get("/{task_id}", response_model=TaskStatusResponse)
async def get_task_status(task_id: str):
    """Get the status of a task by its ID."""
    db: AsyncIOMotorDatabase = get_database()
    
    # Find task in database
    task_doc = await db.task_logs.find_one({"task_id": task_id})
    if not task_doc:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Calculate progress (simplified)
    progress = task_doc.get("progress", 0)
    if task_doc.get("status") == "completed":
        progress = 100
    elif task_doc.get("status") == "processing":
        progress = 50
    
    return TaskStatusResponse(
        task_id=task_doc["task_id"],
        status=task_doc["status"],
        progress=progress,
        file_id=task_doc["file_id"]
    )