from app.database import Base
from sqlalchemy import Columnm,Integer,ForeignKey,String,BigInteger,DateTime
from app.models.Tasks import Task
from datetime import datetime
class TeamStorage(Base):
    __tablename__ = "team_storage"

    team_id = Columnm(Integer, primary_key = True, index = True)
    storage_used = Columnm(BigInteger,default = 0,nullable = False)
    storage_limit = Columnm(BigInteger,nullable = False)
