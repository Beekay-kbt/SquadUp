from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.models.project import Project
from app.schemas.project import ProjectCreate

from app.auth.dependencies import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally: 
        db.close()


@router.post("/projects")
def create_project(
    project: ProjectCreate,
    db: Session = Depends(get_db)
):

    new_project = Project(
        name=project.name,
        description=project.description,
        owner_id=user_id
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


@router.get("/projects")
def get_projects(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return(
        db.query(Project)
        .filter(Project.owner_id == user_id)
        .all()
    )