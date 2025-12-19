from fastapi import APIRouter
from app.api.test import router as test_router
from app.api.recommendations import router as recommendations_router
from app.api.chatbot import router as chatbot_router

router = APIRouter()

router.include_router(test_router, prefix="/test")
router.include_router(recommendations_router, prefix="/recommendations", tags=["Recommendations"])
router.include_router(chatbot_router, prefix="/chatbot", tags=["Chatbot"])
