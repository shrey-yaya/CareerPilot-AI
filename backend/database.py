from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import settings

# Create SQLAlchemy engine for MySQL with pool configuration
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,  # Check connection health before using it
    pool_recycle=3600,   # Recycle connections after 1 hour to prevent stale connections
)

# Database session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Declarative base class for models
Base = declarative_base()

# Dependency generator to get database session per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
