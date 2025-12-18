from fastapi import APIRouter, HTTPException, Body
from app.models.CloudEmissionsRequest import CloudEmissionsRequest
from app.models.CloudEmissionsAnalysis import CloudEmissionsAnalysis
from app.services.recommendation_cloud_service import RecommendationCloudService
import logging

# Configure logging
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/generate-recommendations", response_model=CloudEmissionsAnalysis, summary="Generate Cloud Emissions Recommendations")
async def generate_recommendations(request: CloudEmissionsRequest = Body(...)):
    """
    Generates AI-powered recommendations based on the provided cloud emissions data.

    - **request**: detailed breakdown of cloud usage and emissions.
    - **return**: analysis summary and actionable recommendations.
    """
    try:
        # Initialize service (optimally this would be dependency injected)
        service = RecommendationCloudService()
        
        # Generate recommendations
        logger.info(f"Received request {request.requestId} for recommendation generation.")
        analysis = service.generate_recommendations(request)
        
        return analysis

    except ValueError as e:
        # Handle validation or parsing errors from the service
        logger.warning(f"Validation error processing request {request.requestId}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        # Handle unexpected server errors
        logger.error(f"Internal error processing request {request.requestId}: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred while generating recommendations.")
