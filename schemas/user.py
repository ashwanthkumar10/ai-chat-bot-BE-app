from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr

class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    created_at: datetime

# this config will read the ORM Models and gives the response to the client 
    class Config:
        from_attributes = True