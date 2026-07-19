from sqlalchemy.orm import Session
from app.models.task import Task
from fastapi import HTTPException
def list_tasks(payload, db: Session):

    page = payload.get("page", 1)
    limit = payload.get("limit", 10)

    status = payload.get("status")
    priority = payload.get("priority")

    sort_by = payload.get("sort_by", "created_at")
    order = payload.get("order", "desc")

    
    # Base Query
    query = db.query(Task)


    # Filtering
    if status:
        query = query.filter(Task.status == status)

    if priority:
        query = query.filter(Task.priority == priority)


    # Total Count (before pagination)
    total = query.count()


    # Sorting
    sort_column = getattr(Task, sort_by)

    if order == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())


    # Pagination
    offset = (page - 1) * limit

    tasks = (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )


    return {
        "success": True,
        "data": {
            "total": total,
            "page": page,
            "limit": limit,
            "tasks": tasks
        },
        "message": "Tasks fetched successfully",
        "errors": []
    }



def get_task(task_id: int, db: Session):

    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "success": True,
        "data": task,
        "message": "Task fetched successfully",
        "errors": []
    }


def delete_task(task_id: int, db: Session):

    # Find Task
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    # Validate
    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    # Delete Task
    db.delete(task)

    # Commit
    db.commit()

    # Response
    return {
        "success": True,
        "data": {},
        "message": "Task deleted successfully",
        "errors": []
    }



ALLOWED_TRANSITIONS = {
    "TODO": ["IN_PROGRESS"],
    "IN_PROGRESS": ["TODO", "IN_REVIEW"],
    "IN_REVIEW": ["IN_PROGRESS", "DONE"],
    "DONE": ["IN_REVIEW"]
}


def update_task_status(task_id, payload, db: Session):

    # Find Task
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )


    current_status = task.status
    new_status = payload["status"]


    # Validate Status Transition
    if new_status not in ALLOWED_TRANSITIONS[current_status]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status transition from {current_status} to {new_status}"
        )


    # Update Status
    task.status = new_status

    db.commit()

    db.refresh(task)


    return {
        "success": True,
        "data": task,
        "message": "Task status updated successfully",
        "errors": []
    }



