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

app = FastAPI()

@app.post("/users", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    user = User(email=user_data.email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
print("Testing")


