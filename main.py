# from fastapi import FastAPI
# from models.models import ChatRequest, ChatResponse , ConvoRequest , ConvoResponse
# from services.ai_services import get_ai_response


# app = FastAPI()

# @app.post("/chat", response_model=ChatResponse)
# def chat(request: ChatRequest):
#     reply = get_ai_response(request.message)
#     print("Reply :",reply)
#     return ChatResponse(response=reply)

# @app.post("/conversation" ,response_model=ConvoResponse )
# def conversation(request: ConvoRequest):
#     reply = get_ai_response(request.message)
#     return ConvoResponse

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from db import get_db
from models.user import User
from schemas.user import UserCreate, UserResponse
from models.message import Message
from schemas.message import MessageCreate, MessageResponse
from sqlalchemy.orm import Session
from schemas.chat import ChatRequest, ChatResponse
from services.chat_services import process_chat

app = FastAPI()

#user creation
@app.post("/users", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    user = User(email=user_data.email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
print("Testing")

from models.conversation import Conversation
from schemas.conversation import ConversationCreate, ConversationResponse

#convo creation 
@app.post("/conversations", response_model=ConversationResponse)
def create_conversation(data: ConversationCreate, db: Session = Depends(get_db)):
    convo = Conversation(
        user_id=data.user_id,
        title=data.title
    )
    db.add(convo)
    db.commit()
    db.refresh(convo)
    return convo


# message creation


@app.post("/messages", response_model=MessageResponse)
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

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(data: ChatRequest, db: Session = Depends(get_db)):
    reply = process_chat(db, data.conversation_id, data.message)
    return ChatResponse(reply=reply)