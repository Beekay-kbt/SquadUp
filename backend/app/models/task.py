from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String,
        nullable=False
    )

    description = Column(
        String
    )

    status = Column(
        String,
        default="TODO"
    )

    priority = Column(
        String,
        default="MEDIUM"
    )

    project_id = Column(
        Integer,
        ForeignKey("projects.id")
    )

    assigned_to = Column(
        Integer,
        ForeignKey("users.id")
    )