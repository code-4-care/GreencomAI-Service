from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel
from app.services.green_chatbot_service import GreenChatbotService
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    response: str

@router.post("/ask", response_model=ChatResponse, summary="Ask the EcoBot")
async def ask_chatbot(request: ChatRequest = Body(...)):
    try:
        service = GreenChatbotService()
        answer = service.ask_question(request.question)
        return ChatResponse(response=answer)
    except ValueError as e:
        logger.warning(f"Invalid chat input: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Chatbot service error: {e}")
        raise HTTPException(status_code=500, detail="Internal chatbot service error.")
