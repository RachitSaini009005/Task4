from sqlalchemy.orm import Session
from app.models.Comments import Comment
from app.models.Tasks import Task
from app.models.Users import User
from fastapi import HTTPException
import re
from app.schemas import save_mentions
from sqlalchemy import func
from app.models import Task_activity
from app.services.Mentions import extract_mentions


def Get_comments_for_task(task_id: int, payload, db: Session):

    page = payload.get("page", 1)
    limit = payload.get("limit", 10)
    user_id = payload.get("user_id")
    sort_by = payload.get("sort_by", "created_at")
    order = payload.get("order", "desc")

    # Base Query
    query = db.query(Comment).filter(Comment.task_id == task_id)

    # Optional Filter
    if user_id:
        query = query.filter(Comment.user_id == user_id)

    # Total Count
    total = query.count()

    # Sorting
    sort_column = getattr(Comment, sort_by)

    if order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    # Pagination
    offset = (page - 1) * limit

    comments = (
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
            "comments": comments
        },
        "message": "Comments fetched successfully",
        "errors": []
    }

def save_comment(task_id: int, payload, db: Session):

    comment = Comment(
        task_id=task_id,
        user_id=payload["user_id"],
        content=payload["content"]
    )

    db.add(comment)

    # Generates comment.id before commit
    db.flush()

    return comment
async def add_comment(task_id: int, payload, db):

    # Save Comment
    comment = Comment(
        task_id=task_id,
        user_id=payload["user_id"],
        content=payload["content"]
    )

    db.add(comment)
    db.flush()

    # Parse @mentions
    mentions = re.findall(r'@(\w+)', comment.content)

    for username in mentions:

        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if user is None:
            continue

        # Save Mention
        mention = CommentMention(
            comment_id=comment.id,
            user_id=user.id
        )

        db.add(mention)

        # Save Notification
        notification = Notification(
            recipient_user_id=user.id,
            message=f"You were mentioned in Task {task_id}",
            type="mention",
            is_read=False,
            related_entity_type="task",
            related_entity_id=task_id
        )

        db.add(notification)
        db.flush()

        # Send Real-Time Notification
        await manager.send_personal_message(
            user.id,
            {
                "id": notification.id,
                "message": notification.message,
                "type": notification.type,
                "related_entity_type": notification.related_entity_type,
                "related_entity_id": notification.related_entity_id,
                "created_at": str(notification.created_at)
            }
        )

    db.commit()
    db.refresh(comment)

    return {
        "success": True,
        "data": comment,
        "message": "Comment added successfully",
        "errors": []
    }


def update_comment(comment_id: int, payload, db: Session):

    # Find Comment
    comment = (
        db.query(Comment)
        .filter(Comment.id == comment_id)
        .first()
    )

    if comment is None:
        raise HTTPException(
            status_code=404,
            detail="Comment not found"
        )

    # Update Content
    comment.content = payload["content"]

    # Save Changes
    db.commit()

    db.refresh(comment)

    return {
        "success": True,
        "data": comment,
        "message": "Comment updated successfully",
        "errors": []
    }
def delete_comment(comment_id:int, payload,db:Session):
        
    # Find comment
    comment =(
            db.query(Comment)
            .filter(Comment.id == comment_id)
            .first()
        )
    # Validate
    if not comment:
        raise HTTPException(
             status_code= 404,
             detail = "Comment not found"
        )
    
    # Delete Task 
    db.delete(comment)

    # commit
    db.commit()

    # Response
    return {
        "success":True,
        "data":{},
        "message":"Comment deleted successfully",
        "errors":[]
    }


def get_task_activity(task_id: int, payload, db: Session):

    # Check task exists
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    page = payload.get("page", 1)
    limit = payload.get("limit", 10)
    sort_by = payload.get("sort_by", "created_at")
    order = payload.get("order", "desc")

    # Base Query
    query = (
        db.query(Task_activity)
        .filter(Task_activity.task_id == task_id)
    )

    # Total Count
    total = query.count()

    # Sorting
    sort_column = getattr(Task_activity, sort_by)

    if order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    # Pagination
    offset = (page - 1) * limit

    activities = (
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
            "activities": activities
        },
        "message": "Task activity fetched successfully",
        "errors": []
    }

