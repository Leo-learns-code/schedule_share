from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from psycopg2.extras import DateTimeTZRange
from .. import models, schemas, database

router = APIRouter()

@router.post("/", response_model=schemas.AvailabilityResponse)
def add_availability(
    availability: schemas.AvailabilityCreate, 
    user_id: int, # In a real app, get this from the logged-in token
    db: Session = Depends(database.get_db)
):
    # 1. Create the Range Object
    # bounds='[)' means: Start is inclusive, End is exclusive.
    # This is standard for calendars so 2pm-3pm and 3pm-4pm don't overlap.
    time_range = DateTimeTZRange(
        availability.start_time, 
        availability.end_time, 
        bounds='[)'
    )

    # 2. Try to insert
    try:
        # We use raw SQL here because SQLAlchemy's support for Ranges can be complex for beginners
        # and this ensures we use the Postgres native types correctly.
        query = """
            INSERT INTO availability (user_id, during)
            VALUES (:uid, :rng)
            RETURNING id, user_id, lower(during) as start_time, upper(during) as end_time
        """
        result = db.execute(query, {"uid": user_id, "rng": time_range}).fetchone()
        db.commit()
        
        return result
        
    except IntegrityError:
        db.rollback()
        # This catches the EXCLUDE constraint we made earlier!
        raise HTTPException(
            status_code=400, 
            detail="Time slot overlaps with an existing availability."
        )

@router.get("/{user_id}", response_model=list[schemas.AvailabilityResponse])
def get_availability(user_id: int, db: Session = Depends(database.get_db)):
    query = """
        SELECT id, user_id, lower(during) as start_time, upper(during) as end_time
        FROM availability
        WHERE user_id = :uid
    """
    results = db.execute(query, {"uid": user_id}).fetchall()
    return results