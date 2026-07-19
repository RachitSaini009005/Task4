from datetime import datetime
from pydantic import BaseModel
from typing import List,Dict,Any

# Create Comment Request
class CommentCreate(BaseModel):
    user_id: int
    content: str


# Update Comment Request (optional)
class CommentUpdate(BaseModel):
    content: str


# Comment Response
class CommentResponse(BaseModel):
    id: int
    task_id: int
    user_id: int
    content: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CommentApiResponse(BaseModel):
    success: bool
    data: CommentResponse
    message: str
    errors: List[str]


class CommentListApiResponse(BaseModel):
    success: bool
    data: List[CommentResponse]
    message: str
    errors: List[str]

class CommentUpdate(BaseModel):
    content: str


class DeleteCommentResponse(BaseModel):
    success: bool
    data: Dict[str, Any]
    message: str
    errors: List[str]