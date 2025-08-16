from fastapi import FastAPI
from . import models, database
from .routes import items

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FastAPI Example", description="An example FastAPI application with CRUD operations.")

app.include_router(items.router)
