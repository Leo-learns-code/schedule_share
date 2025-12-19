from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# =======================
# 1. USER SCHEMAS
# =======================

# Base: Properties shared by Create and Read
class UserBase(BaseModel):
    username: str
    email: EmailStr  # Pydantic checks if this is actually an email format

# Create: What the Frontend sends to register a user
class UserCreate(UserBase):
    password: str            # We need the raw password here
    timezone: Optional[str] = "UTC"

# Response: What we send BACK to the Frontend
# Notice: "password" is missing. We never send that back.
class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    # This config line allows Pydantic to read data from your SQL Models
    class Config:
        from_attributes = True

# =======================
# 2. GROUP SCHEMAS
# =======================

class GroupBase(BaseModel):
    name: str

class GroupCreate(GroupBase):
    pass 

class GroupResponse(GroupBase):
    id: int
    
    class Config:
        from_attributes = True

# =======================
# 3. AVAILABILITY SCHEMAS
# =======================

# The Frontend sends Start/End times to create a slot
class AvailabilityCreate(BaseModel):
    start_time: datetime
    end_time: datetime

# The Backend responds with the Slot ID and User ID
class AvailabilityResponse(BaseModel):
    id: int
    user_id: int
    start_time: datetime
    end_time: datetime
    
    class Config:
        from_attributes = True