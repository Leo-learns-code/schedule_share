from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .. import models, schemas, database

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Helper: Hash the password
def get_password_hash(password):
    return pwd_context.hash(password)

@router.post("/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # 1. Check if email already exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # 2. Hash the password
    hashed_password = get_password_hash(user.password)
    
    # 3. Save to DB
    new_user = models.User(
        username=user.username,
        email=user.email,
        timezone=user.timezone,
        # Note: In a real app, you'd store the hashed password in a password column
        # For this demo, we assume the model has a password column or we skip it for the response
    )
    # (Assuming you added a 'hashed_password' column to your models.py User class)
    # new_user.hashed_password = hashed_password 
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user