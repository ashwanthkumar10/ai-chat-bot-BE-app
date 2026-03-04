from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models.message import Message
from schemas.message import MessageCreate, MessageResponse

# message creation
router = APIRouter(prefix="/messsage", tags=["Message"])

@router.post("/messages", response_model=MessageResponse)
def create_message(data: MessageCreate, db: Session = Depends(get_db)):
    msg = Message(
        conversation_id=data.conversation_id,
        role=data.role,
        content=data.content
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg