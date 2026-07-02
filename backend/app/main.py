from fastapi import FastAPI

from app.database.connection import engine, Base
from app.models import user

from app.models import project, task

from app.routes import auth

from app.routes import tasks

from app.routes import projects

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SquadUp API")

app.include_router(
    auth.router,
    prefix="/auth"
)

app.include_router(
    tasks.router
)

app.include_router(
    projects.router
)

@app.get("/")
def home():

    return {
        "message":
        "SquadUp API running 🚀"
    }