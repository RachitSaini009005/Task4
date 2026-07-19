from sqlalchemy import Column, Integer, ForeignKey, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class TaskActivity(Base):
    __tablename__ = "task_activity"

    id = Column(Integer, primary_key=True, index=True)

    task_id = Column(
        Integer,
        ForeignKey("tasks.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    action_type = Column(
        String(50),
        nullable=False
    )

    old_value = Column(Text)

    new_value = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    task = relationship("Task", back_populates="activities")
    user = relationship("User")