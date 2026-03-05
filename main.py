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

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# from schemas.chat import ChatRequest, ChatResponse
from routers.chat_router import router as chat_router
from routers.user_router import router as user_router
from routers.convo_router import router as convo_router
from routers.message_router import router as message_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(chat_router)
app.include_router(user_router)
app.include_router(convo_router)
app.include_router(message_router)