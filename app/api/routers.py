from fastapi import APIRouter
from app.api.test import router as test_router
from app.api.recommendations import router as recommendations_router

router = APIRouter()

router.include_router(test_router, prefix="/test")
router.include_router(recommendations_router, prefix="/generate-recommendations", tags=["Recommendations"])
