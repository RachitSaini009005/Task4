from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.Tasks import list_tasks,cre
from app.dependencies import get_db
from app.schemas.Tasks import (
    TaskCreate,
    TaskUpdate,
    TaskStatusUpdate,
    TaskResponse
)
from app.dependencies.Auth import currentuser
from app.services.Tasks import list_tasks

router = APIRouter(
    prefix="/api/tasks",
    tags=["Tasks"]
)


# GET /api/tasks
@router.get("/")
def get_tasks(
    page: int = 1,
    limit: int = 10,
    status: str = None,
    priority: str = None,
    sort_by: str = "created_at",
    order: str = "desc",
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):

    payload = {
        "page": page,
        "limit": limit,
        "status": status,
        "priority": priority,
        "sort_by": sort_by,
        "order": order
    }

    return list_tasks(payload, db)


# POST /api/tasks
@router.post("/")
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    return create_task(db, task)


# GET /api/tasks/{id}
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    return get_task(task_id, db)


# PUT /api/tasks/{id}
@router.put("/{task_id}")
def update_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    return update_task(
        db,
        task_id,
        task,
    )


# DELETE /api/tasks/{id}
@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    return delete_task(
        db,
        task_id,
    )



# PATCH /api/tasks/{id}/status
@router.patch("/{task_id}/status")
def update_task_status(
    task_id: int,
    status: TaskStatusUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)

):
    return TaskService.update_status(
        db,
        task_id,
        status,
    )

@router.put("/{task_id}")
def update_task_endpoint(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):

    payload = task.model_dump()

    return update_task(
        task_id,
        payload,
        current_user,
        db
    )