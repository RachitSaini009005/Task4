from datetime import date, datetime
from enum import Enum
from typing import List, Optional
from typing import Dict,List,Any
from pydantic import BaseModel


# ---------------- Enums ---------------- #

class PriorityEnum(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class StatusEnum(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    IN_REVIEW = "IN_REVIEW"
    DONE = "DONE"


# ---------------- Create Task ---------------- #

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: PriorityEnum
    due_date: Optional[date] = None
    team_id: int
    assignees: List[int]


# ---------------- Update Task ---------------- #

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[PriorityEnum] = None
    due_date: Optional[date] = None
    team_id: Optional[int] = None
    assignees: Optional[List[int]] = None


# ---------------- Update Status ---------------- #

class TaskStatusUpdate(BaseModel):
    status: StatusEnum


# ---------------- Response ---------------- #

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: PriorityEnum
    status: StatusEnum
    due_date: Optional[date]
    team_id: int
    created_by: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True      # Pydantic v2
        # orm_mode = True            # Use this instead if using Pydantic v1


class DeleteTaskResponse(BaseModel):
    success: bool
    data: Dict[str, Any]
    message: str
    errors: List[str]


