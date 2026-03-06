from sqlalchemy.orm import Session
from models.message import Message
from models.conversation import Conversation
from services.ai_services import get_ai_response


def process_chat(db: Session, conversation_id, user_message: str) -> str:
    # 1️⃣ Check if conversation exists
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id
    ).first()

    print("conversation" , conversation)
    if not conversation:
        raise ValueError("Conversation not found")
    
    # title logic
    if not conversation.title:
        conversation.title = user_message.strip()[:60]
        print("convo title " , conversation.title)
        db.add(conversation)
        db.flush()


    # 2️⃣ Save user message
    user_msg = Message(
        conversation_id=conversation_id,
        role="user",
        content=user_message
    )
    db.add(user_msg)
    db.flush()

    # 3️⃣ Fetch full conversation history ordered by time
    messages = (db.query(Message).filter(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.desc())
        .limit(20)
        .all()
)
    
    messages.reverse()

    # 4️⃣ Convert DB messages into Gemini format
    history = []
    for msg in messages:
        role = msg.role
          # Convert DB role to Gemini role
        if role == "assistant":
            role = "model"

        history.append({
            "role": role,
            "parts": [{"text": msg.content}]
        })
    system_prompt = {
    "role": "user",
    "parts": [{
        "text": "You are a helpful AI assistant. Answer clearly and concisely."
    }]
}

    history.insert(0, system_prompt)    

    # 5️⃣ Call AI with full history
    try:
        ai_reply = get_ai_response(history)

    # 6️⃣ Save assistant reply
        assistant_msg = Message(
        conversation_id=conversation_id,
        role="assistant",
        content=ai_reply
         )
        db.add(assistant_msg)
        db.commit()
        db.refresh(assistant_msg)

    # 7️⃣ Return reply
        return ai_reply

    except Exception as e:
        db.rollback()  # undo user message insert
        print("AI service error:", str(e))
        raise RuntimeError("AI service failed") from e 
      