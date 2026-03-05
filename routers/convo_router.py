from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models.conversation import Conversation
from models.message import Message
from schemas.conversation import ConversationCreate, ConversationResponse


router = APIRouter(prefix="/convo" , tags=["Conversation"])

#convo creation 
@router.post("/" , response_model=ConversationResponse)
def create_conversation(data: ConversationCreate, db: Session = Depends(get_db)):
    conversation = Conversation(
        user_id=data.user_id,
        title=data.title
    )
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation

#get a convo
@router.get("/{conversation_id}" , response_model=ConversationResponse)
def get_conversation(conversation_id : str , db:Session = Depends(get_db)):
    conversation = (db.query(Conversation).filter(Conversation.id == conversation_id).first())
    if not conversation:
        raise HTTPException(status_code=404 , detail="Conversation not found")
    return conversation

@router.get("/{conversation_id}/messages")
def get_messages(conversation_id: str, db: Session = Depends(get_db)):

    messages = (
        db.query(Message)
        .filter(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc())
        .all()
    )

    return messages

@router.get("/", response_model=list[ConversationResponse])
def get_conversations(db: Session = Depends(get_db)):

    conversations = (
        db.query(Conversation)
        .order_by(Conversation.created_at.desc())
        .all()
    )

    return conversations