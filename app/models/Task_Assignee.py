from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class TaskAssignee(Base):

    __tablename__ = "task_assignees"

    task_id = Column(
        Integer,
        ForeignKey("tasks.id"),
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        primary_key=True
    )

    task = relationship("Task", back_populates="assignees")

    user = relationship("User", back_populates="assigned_tasks")