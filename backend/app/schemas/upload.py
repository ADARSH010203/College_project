from pydantic import BaseModel
from typing import Optional

class UploadResponse(BaseModel):
    task_id: str
    file_id: str
    status: str

class UploadRequest(BaseModel):
    domain_hint: Optional[str] = None