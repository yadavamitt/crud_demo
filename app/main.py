from fastapi import FastAPI

from . import models
from .database import engine
from .routers import items

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI CRUD Boilerplate",
    description="A minimal boilerplate showing CRUD operations with FastAPI + SQLAlchemy",
    version="1.0.0",
)

app.include_router(items.router)


@app.get("/")
def root():
    return {"message": "FastAPI CRUD boilerplate is running. See /docs for API docs."}
