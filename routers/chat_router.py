from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from schemas.chat import ChatRequest, ChatResponse
from services.chat_services import process_chat

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat_endpoint(data: ChatRequest, db: Session = Depends(get_db)):
    try:
        reply = process_chat(db, data.conversation_id, data.message)

        return {
            "reply": reply
        }

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    except RuntimeError as e:
        raise HTTPException(status_code=503, detail="AI service unavailable")

    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")