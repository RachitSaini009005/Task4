from pydantic import BaseModel
class TaskSummaryResponse(BaseModel):
    status: str
    count: int

class WorkloadResponse(BaseModel):
    user_id: int
    user_name: str
    total_tasks: int

