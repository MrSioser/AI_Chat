from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Message(BaseModel):
    role: str 
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow) 
    tokens_used: int = 0
    cost: float = 0.0 

class UserMessageRequest(BaseModel):
    content: str

class ChatSession(BaseModel):
    id: Optional[str] = Field(alias="_id")
    created_at: datetime
    messages: List[Message] = Field(default_factory=list)
    total_cost: float = 0.0


    class Config:
        populate_by_name = True