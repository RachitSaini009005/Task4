from app.database import Base
from sqlalchemy import Column,Integer
class User(Base):
    __tablename__ = "comments"

    id = Column(Integer,primary_key= True , index = True)