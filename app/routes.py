from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse
from app.engine import get_rule_based_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    result = get_rule_based_response(payload.message)
    return result