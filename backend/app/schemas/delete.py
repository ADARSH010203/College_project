from pydantic import BaseModel

class DeleteRequest(BaseModel):
    file_id: str

class DeleteResponse(BaseModel):
    success: bool