from sqlalchemy.orm import Session
from app.models.File_Attachment import File_attachment
from fastapi import UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.models.Tasks import Task
from app.models.File_Attachment import File_attachment
from app.models.TeamStorage import TeamStorage
from fastapi.responses import FileResponse

import os
import shutil

UPLOAD_FOLDER = "uploads"
def list_File_Attachments(payload, db: Session):

    # Pagination
    page = payload.get("page", 1)
    limit = payload.get("limit", 10)

    # Filters
    search = payload.get("search")
    task_id = payload.get("task_id")
    file_type = payload.get("file_type")

    # Sorting
    sort_by = payload.get("sort_by", "created_at")
    order = payload.get("order", "desc")

    # Base Query
    query = db.query(File_attachment)

    # Search by file name
    if search:
        query = query.filter(
            File_attachment.file_name.ilike(f"%{search}%")
        )

    # Filter by Task
    if task_id:
        query = query.filter(
            File_attachment.task_id == task_id
        )

    # Filter by File Type
    if file_type:
        query = query.filter(
            File_attachment.file_type == file_type
        )

    # Total Records
    total = query.count()

    # Sorting
    sort_column = getattr(File_attachment, sort_by)

    if order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    # Pagination
    offset = (page - 1) * limit

    attachments = (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )

    # Total Pages
    total_pages = (total + limit - 1) // limit

    return {
        "success": True,
        "data": {
            "items": attachments,
            "total": total,
            "page": page,
            "limit": limit,
            "total_pages": total_pages
        },
        "message": "File attachments fetched successfully",
        "errors": []
    }


async def upload_attachment(
    task_id: int,
    file: UploadFile,
    user_id: int,
    db: Session
):

    # 1. Check Task Exists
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

    # 2. Validate File Type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Invalid file type"
        )

    # 3. Read File & Validate Size
    contents = await file.read()

    file_size = len(contents)

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds 10 MB"
        )

    # Reset File Pointer
    file.file.seek(0)

    # 4. Get Team Storage
    storage = (
        db.query(TeamStorage)
        .filter(TeamStorage.team_id == task.team_id)
        .first()
    )

    if storage is None:
        raise HTTPException(
            status_code=404,
            detail="Team storage not found"
        )

    # 5. Check Team Storage Limit
    if storage.storage_used + file_size > storage.storage_limit:
        raise HTTPException(
            status_code=400,
            detail="Team storage limit exceeded"
        )

    # 6. Create Folder
    folder = os.path.join(
        UPLOAD_FOLDER,
        f"team-{task.team_id}",
        f"task-{task.id}"
    )

    os.makedirs(folder, exist_ok=True)

    # 7. Create File Path
    file_path = os.path.join(
        folder,
        file.filename
    )

    # 8. Save File
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 9. Save Attachment Record
    attachment = File_attachment(
        task_id=task.id,
        file_name=file.filename,
        file_path=file_path,
        file_type=file.content_type,
        file_size=file_size,
        uploaded_by=user_id
    )

    db.add(attachment)

    # 10. Update Team Storage
    storage.storage_used += file_size

    # 11. Commit
    db.commit()

    db.refresh(attachment)

    # 12. Return Response
    return {
        "success": True,
        "data": attachment,
        "message": "Attachment uploaded successfully",
        "errors": []
    }

def download_attachment(
    attachment_id: int,
    db: Session
):

    # Check Attachment Exists
    attachment = (
        db.query(File_attachment)
        .filter(File_attachment.id == attachment_id)
        .first()
    )

    if attachment is None:
        raise HTTPException(
            status_code=404,
            detail="Attachment not found"
        )

    # Check File Exists on Disk
    if not os.path.exists(attachment.file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    # Download File
    return FileResponse(
        path=attachment.file_path,
        filename=attachment.file_name,
        media_type=attachment.file_type
    )

def delete_attachment(
    attachment_id: int,
    db: Session
):

    # Check Attachment Exists
    attachment = (
        db.query(File_attachment)
        .filter(File_attachment.id == attachment_id)
        .first()
    )

    if attachment is None:
        raise HTTPException(
            status_code=404,
            detail="Attachment not found"
        )

    # Get Team Storage
    storage = (
        db.query(TeamStorage)
        .filter(
            TeamStorage.team_id == attachment.task.team_id
        )
        .first()
    )

    # Delete Physical File
    if os.path.exists(attachment.file_path):
        os.remove(attachment.file_path)

    # Update Team Storage
    if storage:
        storage.storage_used -= attachment.file_size

        if storage.storage_used < 0:
            storage.storage_used = 0

    # Delete Database Record
    db.delete(attachment)

    db.commit()

    return {
        "success": True,
        "data": {},
        "message": "Attachment deleted successfully",
        "errors": []
    }

def get_team_storage(
    team_id: int,
    db: Session
):

    storage = (
        db.query(TeamStorage)
        .filter(TeamStorage.team_id == team_id)
        .first()
    )

    if storage is None:
        raise HTTPException(
            status_code=404,
            detail="Team storage not found"
        )

    return {
        "success": True,
        "data": {
            "team_id": storage.team_id,
            "storage_used": storage.storage_used,
            "storage_limit": storage.storage_limit,
            "storage_available": storage.storage_limit - storage.storage_used
        },
        "message": "Team storage fetched successfully",
        "errors": []
    }