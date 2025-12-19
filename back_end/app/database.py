from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv() # Load your .env file

# 1. Get the URL
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# 2. Create the "Engine" (The core connection)
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Create a "SessionLocal" class
# Each time a user hits an endpoint, we create a new session from this factory.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. The Base class
# All your database tables (in models.py) will inherit from this.
Base = declarative_base()

# 5. Dependency
# This is a helper function to get a database session and close it when done.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()