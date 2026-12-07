from os import getenv
from typing import Optional

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

load_dotenv()

CONNECTION_STRING = getenv("DATABASE_URL")

engine = create_async_engine(
    CONNECTION_STRING,
    echo=True,
    pool_size=20,
    max_overflow=0,
    pool_timeout=30,
)

async_session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


class DBConnectionHandler:
    def __init__(self):
        self.session: Optional[AsyncSession] = None

    async def __aenter__(self):
        self.session = async_session()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session is None:
            return

        if exc_type is not None:
            await self.session.rollback()

        await self.session.close()
        self.session = None
