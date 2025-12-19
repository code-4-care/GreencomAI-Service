from fastapi import APIRouter, HTTPException, Body
from app.models.CloudEmissionsRequest import CloudEmissionsRequest
from app.models.CloudEmissionsAnalysis import CloudEmissionsAnalysis
from app.services.recommendation_cloud_service import RecommendationCloudService
import logging

<<<<<<< HEAD
=======

>>>>>>> c52b0beb311c78ee94b370ce62fd18a7f399bde2
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/generate-recommendations", response_model=CloudEmissionsAnalysis, summary="Generate Cloud Emissions Recommendations")
async def generate_recommendations(request: CloudEmissionsRequest = Body(...)):

    try:
        service = RecommendationCloudService()
        
        logger.info(f"Received request {request.requestId} for recommendation generation.")
        analysis = service.generate_recommendations(request)
        
        return analysis

    except ValueError as e:
        logger.warning(f"Validation error processing request {request.requestId}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        logger.error(f"Internal error processing request {request.requestId}: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred while generating recommendations.")
