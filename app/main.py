# ./app/main.py

#  main file for the application


from fastapi import FastAPI
from app.db import Base, engine
from app.routers import telegram
from app.config import settings
import logging


from app.routers import tasks
from app.routers import categories
from app.routers import telegram


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("############ --- Starting the application")

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal Agent")
app.include_router(telegram.router, tags=["telegram"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(categories.router, prefix="/categories", tags=["categories"])


@app.get("/health")
def health_check():
    return {"status": "ok"}
    


