from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter()

@router.post("/", response_model=schemas.GroupResponse)
def create_group(group: schemas.GroupCreate, db: Session = Depends(database.get_db)):
    new_group = models.Group(name=group.name)
    db.add(new_group)
    db.commit()
    db.refresh(new_group)
    return new_group

@router.post("/{group_id}/join", response_model=schemas.UserResponse)
def join_group(group_id: int, user_id: int, db: Session = Depends(database.get_db)):
    # 1. Check if group exists
    group = db.query(models.Group).filter(models.Group.id == group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")

    # 2. Add user to group_members (Manual SQL insert is often easier for Many-to-Many)
    # Note: This is a simplified way to do it using raw SQL for the join table
    try:
        sql = "INSERT INTO group_members (group_id, user_id) VALUES (:g, :u)"
        db.execute(sql, {"g": group_id, "u": user_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="User likely already in group")

    # Return the user who joined
    return db.query(models.User).filter(models.User.id == user_id).first()