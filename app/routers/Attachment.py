from typing import Optional
from fastapi import APIRouter ,Depends,Query,HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.schemas.File_Attachment import FileAttachmentResponse
from app.services.File_Attachments import get_team_storage,delete_attachment,download_attachment,list_File_Attachments,upload_attachment

router = APIRouter(prefix= "/file_attachments",tags=["Attachemnts"])

ALLOWED_SORT_FIELDS = ["created_at","file_name","file_size"]

@router.get("/",response_model=FileAttachmentResponse)
def list_file_attachments(
    page:int = Query(1, g1 = 1, description = "Page number"),
    size: int= Query(10, g1 =1 , le = 100,description = "Item per page"),
    search: Optional[str] = Query(None, description="Search by a specific task"),
    task_id : Optional[int] = Query(None, description= "Filter by a specific task"),
    file_name: Optional[str] = Query(None,description = "Filter by file name"),
    file_type : Optional[str] = Query(None,description= "Filter by MIME type"),
    order : str = Query("desc",regex="^(asc|desc)$",description="Sort order:asc or desc"),
    sort_by : str = Query("created_by",description= "Field to sort by"),
    db: Session = Depends(get_db)

):
    
    if sort_by not in ALLOWED_SORT_FIELDS:
        raise HTTPException(status_code= 400, detail= f"Sorting by '{sort_by}' is not supported. Choose from {ALLOWED_SORT_FIELDS}"
                            )
    
    items , total, total_pages = list_File_Attachments(
        db = db,
        page = page,
        size = size,
        search = search,
        task_id = task_id,
        file_type = file_type,
        sort_by = sort_by,
        order = order
    )

    return{
        "items":items,
        "total":total,
        "page":page,
        "size":size,
        "pages":total_pages
    }


@router.post("/{task_id}/attachments")
async def upload_attachment_endpoint(
    task_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(currentuser)
):

    return await upload_attachment(
        task_id=task_id,
        file=file,
        user_id=current_user.id,
        db=db
    )

@router.get("/attachments/{attachment_id}")
def download_attachment_endpoint(
    attachment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(currentuser)
):

    return download_attachment(
        attachment_id=attachment_id,
        db=db
    )


@router.delete("/attachments/{attachment_id}")
def delete_attachment_endpoint(
    attachment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(currentuser)
):

    return delete_attachment(
        attachment_id=attachment_id,
        db=db
    )


@router.get("/teams/{team_id}/storage")
def get_team_storage_endpoint(
    team_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return get_team_storage(
        team_id=team_id,
        db=db
    )


