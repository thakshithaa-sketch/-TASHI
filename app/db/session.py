
from sqlalchemy import URL, create_engine

from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from app.core.config import settings


# Build the database connection URL safely.
database_url = URL.create(
    drivername="mysql+pymysql",
    username=settings.db_user,
    password=settings.db_password,
    host=settings.db_host,
    port=settings.db_port,
    database=settings.db_name,
    query={"charset": "utf8mb4"},
)


# Create the SQLAlchemy engine.
engine = create_engine(
    database_url,
    pool_pre_ping=True,
)


# Base class for all database models.
class Base(DeclarativeBase):
    pass


# Factory for creating database sessions.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

# Provides a database session to FastAPI endpoints.
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
        