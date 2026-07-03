# 写会话工厂
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession
from src.config import Config
from sqlmodel import SQLModel, create_engine
from sqlalchemy.orm import sessionmaker

async_engine = AsyncEngine(
    create_engine(
        Config.DATABASE_URL,
        # 打印所有 ORM 生成的 SQL 语句到控制台
        echo=True
    )
)


async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_ssession() -> AsyncSession:
    Session = sessionmaker(
        bind=async_engine,
        expire_on_commit=False,
        class_=AsyncSession
    )
    async with Session() as session:
        yield session
