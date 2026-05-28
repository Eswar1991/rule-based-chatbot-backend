from pydantic import BaseModel
from typing import List, Optional

class DebugStep(BaseModel):
    step: str
    details: str

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    answer: str
    backend_type: str
    debug: dict
    