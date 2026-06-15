import importlib.util
import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

dotenv_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set. Ensure inventory_api/.env exists and is loaded.")

# SQLAlchemy's default PostgreSQL dialect may require an explicit driver.
# If psycopg is installed, use the psycopg driver name for modern SQLAlchemy compatibility.
if DATABASE_URL.startswith("postgresql://"):
    if importlib.util.find_spec("psycopg") is not None:
        DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://", 1)
    elif importlib.util.find_spec("psycopg2") is None:
        raise RuntimeError(
            "DATABASE_URL uses postgresql:// but neither psycopg2 nor psycopg is installed. "
            "Install psycopg2 or use a DATABASE_URL starting with postgresql+psycopg://."
        )

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()