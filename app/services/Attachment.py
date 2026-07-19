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