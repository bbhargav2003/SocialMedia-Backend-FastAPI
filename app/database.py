#Think of it as your database connection manager — it handles how your app talks to PostgreSQL using SQLAlchemy.

# Core engine and metadata
from sqlalchemy import create_engine
from .config import settings

# ORM essentials
from sqlalchemy.orm import declarative_base,sessionmaker


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#This line specifies where your database lives and how to connect to it:
SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

#This line actually connects SQLAlchemy to PostgreSQL:
engine = create_engine(SQLALCHEMY_DATABASE_URL)

#Whenever FastAPI needs to query or insert data, it creates a session from SessionLocal.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Basically, it registers all models under one “declarative base.
Base = declarative_base()
