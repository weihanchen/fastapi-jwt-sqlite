from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from app.core.config import settings

# 同步資料庫引擎（用於初始化）
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)

# 非同步資料庫引擎
async_engine = create_async_engine(
    settings.database_url.replace("sqlite:///", "sqlite+aiosqlite:///"),
    echo=settings.debug
)

# 同步會話
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 非同步會話
AsyncSessionLocal = sessionmaker(
    async_engine, class_=AsyncSession, expire_on_commit=False
)

# 基礎模型類
Base = declarative_base()


def get_db():
    """同步資料庫會話依賴"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_async_db():
    """非同步資料庫會話依賴"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
