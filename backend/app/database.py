# Import required modules from SQLAlchemy for database connection and ORM
from sqlalchemy import create_engine  # Used to create a SQLAlchemy engine instance
from sqlalchemy.ext.declarative import declarative_base  # Used to create a base class for models
from sqlalchemy.orm import sessionmaker  # Used to create a session factory for database sessions
import os  # For accessing environment variables
from dotenv import load_dotenv  # For loading environment variables from a .env file


# Load environment variables from the .env file
# This allows you to keep sensitive information (like DB credentials) out of your codebase
load_dotenv("../configure.env")


# Retrieve database connection parameters from environment variables
# If a variable is not set, a default value is used
DB_USER = os.getenv("DB_USER", "postgres")  # Database username
DB_PASSWORD = os.getenv("DB_PASSWORD", "")  # Database password
DB_HOST = os.getenv("DB_HOST", "localhost")  # Database host address
DB_PORT = os.getenv("DB_PORT", "5432")  # Database port (default PostgreSQL port)
DB_NAME = os.getenv("DB_NAME", "iot_db")  # Database name


# Build the database URL in SQLAlchemy format
# Example: postgresql://user:password@host:port/dbname
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


# Create the SQLAlchemy engine
# The engine manages the connection pool and database dialect
engine = create_engine(DATABASE_URL)


# Create a configured "SessionLocal" class
# Each instance of SessionLocal will be a database session
# autocommit=False: Transactions are not committed automatically
# autoflush=False: Changes are not flushed to the database automatically
# bind=engine: Sessions will use the above engine
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Create a base class for all ORM models
# All SQLAlchemy models should inherit from this Base class
Base = declarative_base()


def init_db():
    """
    Initialize the database by creating all tables.
    
    This function:
    - Creates all tables defined in models.py
    - Should be called when the application starts
    - Is safe to call multiple times (won't recreate existing tables)
    """
    from app.models import Device, Telemetry  # Import models to register them
    
    # Create all tables defined in the models
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully")