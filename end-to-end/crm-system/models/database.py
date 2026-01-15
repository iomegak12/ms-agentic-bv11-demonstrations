"""
Database configuration and session management for Customer Management System.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Database configuration
DATABASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "db")
DATABASE_PATH = os.path.join(DATABASE_DIR, "customers.db")
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # Needed for SQLite
    echo=False  # Set to True for SQL query logging
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create declarative base for models
Base = declarative_base()


def init_db():
    """Initialize database tables."""
    # Ensure db directory exists
    os.makedirs(DATABASE_DIR, exist_ok=True)
    
    # Create all tables
    Base.metadata.create_all(bind=engine)


def get_session():
    """
    Get a database session.
    
    Yields:
        Session: SQLAlchemy database session
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
