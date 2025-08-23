from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

from src.settings import TORTOISE_ORM
from src.routers.conversations import router

app = FastAPI(title="Summarizer Test Task", version="0.1.0")

app.include_router(router)


register_tortoise(
    app,
    config=TORTOISE_ORM,
    add_exception_handlers=True,
)
