import asyncio
from app.db.session import engine
from app.db.models import User, Note
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy import MetaData

metadata = MetaData()

async def init_models():
    async with engine.begin() as conn:
        # Import models here so they are registered with SQLAlchemy's metadata
        await conn.run_sync(User.metadata.create_all)
        await conn.run_sync(Note.metadata.create_all)

if __name__ == "__main__":
    asyncio.run(init_models())
