from typing import Any
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from tortoise import Tortoise
from src.main import app


@pytest_asyncio.fixture(scope="session", autouse=True)
async def init_db() -> Any:
    await Tortoise.init(
        db_url="sqlite://:memory:",
        modules={"models": ["src.models"]},
    )
    await Tortoise.generate_schemas()
    yield
    await Tortoise.close_connections()


@pytest_asyncio.fixture
async def client() -> Any:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
