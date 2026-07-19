# /api/tasks/:id/comments
# GET
# Get comments for task

from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db,currentuser
from app.schemas import CommentResponse,CommentUpdate,update_comment
from app.services import Get_comments_for_task,Add_comment_to_Task,delete_comment
from app.models.Users import User
router = APIRouter(
    prefix="/api/tasks",
    tags= ["comments"]
)


@router.get("/{task_id}/comments", response_model = CommentResponse)
def get_comments_for_task(
    task_id: int,
    page: int = 1,
    limit: int = 10,
    user_id: int = None,
    sort_by: str = "created_at",
    order: str = "desc",
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    payload = {
        "page": page,
        "limit": limit,
        "user_id": user_id,
        "sort_by": sort_by,
        "order": order,
    }

    return Get_comments_for_task(task_id, payload, db)


# /api/tasks/:id/comments
# POST
# Add comment
@router.post("/{task_id}/comments")
def Add_comment(db:Session,task_id):
    payload = {
        "user_id":User.id,

    }
    
    return Add_comment_to_Task(task_id, payload , db)





# /api/comments/:id
# PUT
# Edit comment

@router.put("/{comment_id}")
def update_comment_endpoint(
    comment_id: int,
    comment: CommentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)

):
    payload = comment.model_dump()

    return update_comment(comment_id, payload, db)

# /api/comments/:id delete
@router.delete("/{comment_id}")
def delete_task(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(currentuser)
):
    return delete_comment(
        db,
        comment_id,
    )