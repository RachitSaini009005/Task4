from pydantic import BaseModel
from typing import List

class TaskAssigneeCreate(BaseModel):
    task_id: int
    user_id: int

class TaskAssigneeResponse(BaseModel):
    task_id: int
    user_id: int

    class Config:
        from_attributes = True      # Pydantic v2

class AssignUsersSchema(BaseModel):
    user_ids: List[int]
#     {
#     "user_ids": [1, 5, 8]
# }


class TaskAssigneeAPIResponse(BaseModel):
    success: bool
    data: Any
    message: str
    errors: List[str]