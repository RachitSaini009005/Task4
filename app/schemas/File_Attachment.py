from datetime import datetime
from pydantic import BaseModel


class FileAttachmentResponse(BaseModel):

    id: int
    task_id: int
    file_name: str
    file_path: str
    file_type: str
    file_size: int
    uploaded_by: int
    created_at: datetime

    class Config:
        from_attributes = True


class TeamStorageResponse(BaseModel):

    team_id: int
    storage_used: int
    storage_limit: int
    storage_available: int

    class Config:
        from_attributes = True

class FileAttachmentAPIResponse(BaseModel):

    success: bool
    data: Any
    message: str
    errors: List[str]