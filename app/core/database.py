"""
PBO-MIS
Database Configuration

Provides:

- SQLAlchemy Engine
- Database Session
- Declarative Base
- Database Initialization

Python : 3.14
Database : SQLite
ORM : SQLAlchemy
"""

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

# ==========================================================
# Database Folder
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_FILE = DATABASE_DIR / "pbo_mis.db"

DATABASE_URL = f"sqlite:///{DATABASE_FILE}"

# ==========================================================
# SQLAlchemy Engine
# ==========================================================

engine = create_engine(
    DATABASE_URL,
    echo=False,
    future=True,
)

# ==========================================================
# Session Factory
# ==========================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    future=True,
)

# ==========================================================
# Base Model
# ==========================================================


class Base(DeclarativeBase):
    """
    Base class for all ORM models.
    """

    pass


# ==========================================================
# Database Session
# ==========================================================


def get_session():
    """
    Returns a new SQLAlchemy session.

    Example:

        with get_session() as session:
            ...
    """

    return SessionLocal()


# ==========================================================
# Database Initialization
# ==========================================================


def initialize_database():
    print("=" * 60)
    print("DATABASE FILE:", DATABASE_FILE)
    print("DATABASE URL :", DATABASE_URL)
    print("=" * 60)

    Base.metadata.create_all(bind=engine)


# ==========================================================
# Utility
# ==========================================================


def database_exists() -> bool:
    """
    Returns True if the SQLite database already exists.
    """

    return DATABASE_FILE.exists()


def database_path() -> str:
    """
    Returns the absolute database path.
    """

    return str(DATABASE_FILE)