# from sqlalchemy import Column, Integer, String, Float, Text, JSON
from sqlalchemy import create_engine, Column, Integer, String, Float, Text, JSON
import sqlalchemy
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel

DATABASE_URL = "sqlite:///./data.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = sqlalchemy.orm.declarative_base()

class Recipe(Base):
    __tablename__ = "recipes"
    id=Column(Integer, primary_key = True)
    cuisine = Column(String(32))
    title = Column(String(32))
    rating = Column(Float)
    prep_time = Column(Integer)
    cook_time = Column(Integer)
    total_time = Column(Integer)
    description= Column(Text)
    nutrients = Column(JSON)
    serves = Column(String(32))

# Create tables
# Base.metadata.delete_all(bind=engine)
Base.metadata.create_all(bind=engine)

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()