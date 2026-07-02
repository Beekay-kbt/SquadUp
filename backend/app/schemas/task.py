from pydantic import BaseModel

class TaskCreate(BaseModel):

    title: str
    description: str | None = None
    priority: str = "MEDIUM"
    project_id: int