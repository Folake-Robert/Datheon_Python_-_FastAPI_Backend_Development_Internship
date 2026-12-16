from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

# 1. Database URL (using SQLite with the async aiosqlite driver)
DATABASE_URL = "sqlite+aiosqlite:///./books.db"

# 2. Create the async engine
# check_same_thread=False is required specifically for SQLite in FastAPI
engine = create_async_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False},
    echo=True  # Logs SQL queries to the terminal (helpful while developing)
)

# 3. Create the session factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# 4. Base class for your database table models
class Base(DeclarativeBase):
    pass

# 5. FastAPI dependency to provide a database session per request
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
