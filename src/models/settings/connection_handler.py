import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()


class DBConnectionHandler:
    def __init__(self):
        host = os.getenv("DB_HOST", "localhost")
        port = os.getenv("POSTGRES_PORT", "5432")
        database = os.getenv("POSTGRES_DB")
        user = os.getenv("POSTGRES_USER")
        password = os.getenv("POSTGRES_PASSWORD")

        self.__conection_string = f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{database}"
        self.__engine = None
        self.session: AsyncSession | None = None

    def connect_to_database(self):
        self.__engine = create_async_engine(
            self.__conection_string, echo=False, pool_size=False, max_overflow=0, pool_timeout=30
        )
        return self.__engine

    def get_engine(self):
        return self.__engine

    async def __aenter__(self):
        async_session = sessionmaker(
            bind=self.__engine, class_=AsyncSession, expire_on_commit=False
        )
        self.session = async_session()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.session.close()
