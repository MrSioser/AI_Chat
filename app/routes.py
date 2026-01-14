from fastapi import APIRouter, HTTPException, status
from app.database import db
from app.schemas import ChatSession, Message, UserMessageRequest
from app.services import get_ai_response
from datetime import datetime
from bson import ObjectId

router = APIRouter()

@router.post("/chat/start", response_model=ChatSession, status_code=status.HTTP_201_CREATED)
async def start_chat():

    session_data = {
        "created_at": datetime.utcnow(),
        "messages": [],
        "total_cost": 0.0
    }

    result = await db.sessions.insert_one(session_data)

    return ChatSession(
        id=str(result.inserted_id),
        created_at=session_data["created_at"],
        messages=[],
        total_cost=0.0
    )

@router.get("/chat/{session_id}", response_model=ChatSession)
async def get_chat_history(session_id: str):

    session = await db.sessions.find_one(
        {"_id": ObjectId(session_id)}
    )

    if not session:
        raise HTTPException(status_code=404, detail="Сесію не знайдено")

    session["_id"] = str(session["_id"])
    return session

@router.post("/chat/{session_id}", response_model=Message)
async def send_message(session_id: str, user_input: UserMessageRequest):

    session = await db.sessions.find_one(
        {"_id": ObjectId(session_id)}
    )

    if not session:
        raise HTTPException(status_code=404, detail="Сесію не знайдено")

    messages_for_ai = [
        {"role": m["role"], "content": m["content"]}
        for m in session.get("messages", [])
    ]

    messages_for_ai.append(
        {"role": "user", "content": user_input.content}
    )

    ai_result = await get_ai_response(messages_for_ai)

    if not ai_result:
        raise HTTPException(status_code=500, detail="Помилка OpenAI API")

    user_msg = Message(
        role="user",
        content=user_input.content,
        tokens_used=ai_result["prompt_tokens"],
        cost=ai_result["input_cost"]
    )

    ai_msg = Message(
        role="assistant",
        content=ai_result["content"],
        tokens_used=ai_result["completion_tokens"],
        cost=ai_result["output_cost"]
    )

    await db.sessions.update_one(
        {"_id": ObjectId(session_id)},
        {
            "$push": {
                "messages": {
                    "$each": [user_msg.dict(), ai_msg.dict()]
                }
            },
            "$inc": {
                "total_cost": ai_result["total_cost"]
            }
        }
    )

    return ai_msg
