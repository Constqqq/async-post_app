import asyncio
from fastapi import FastAPI
from api.router import common_router
from core.handlers import register_exception_handlers
from core.database import Base, engine
from sqlalchemy.ext.asyncio import AsyncEngine

app = FastAPI()
app.include_router(common_router)
register_exception_handlers(app)


async def init_models():
	async with engine.begin() as conn:
		await conn.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def on_startup():
	await init_models()