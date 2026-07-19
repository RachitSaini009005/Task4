# 3. File Attachment APIs
# Database Schema:
# Task Attachments Table:
# id, task_id, file_name, file_path, file_type
# file_size, uploaded_by, created_at
# Team Storage Table (or column on Teams):
# team_id, storage_used, storage_limit
from app.database import Base
from sqlalchemy import Columnm,Integer,ForeignKey,String,BigInteger,DateTime
from app.models.Tasks import Task
from datetime import datetime
# from app.models.Teams import teams
class File_attachment(Base):

    __tablename__ = "File_attachment"

    id = Columnm(Integer,Primary_key = True , index =True)
    task_id = Columnm(Integer,ForeignKey("teams.id"),nullable = False)
    file_name = Columnm(String(255),nullable = False)
    file_path = Columnm(String(512),nullable = False)
    file_size =  Columnm(BigInteger,nullable = False)
    uploaded_by = Columnm(Integer, nullable = False)
    created_at = Columnm(DateTime, default = datetime.now(datetime.timezone.utc),nullable = False)

