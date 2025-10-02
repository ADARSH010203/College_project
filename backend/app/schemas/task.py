from pydantic import BaseModel

class TaskStatusResponse(BaseModel):
    task_id: str
    status: str  # queued, processing, done, error
    progress: int  # 0-100
    file_id: str