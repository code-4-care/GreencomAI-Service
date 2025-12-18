from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class EstimatedImpact(BaseModel):
    """
    Estimated impact of a recommendation.
    """
    co2ReductionTons: float = Field(..., description="Estimated CO2 reduction in Metric Tons")
    costSavingsUsd: float = Field(..., description="Estimated cost savings in USD")

class RecommendationItem(BaseModel):
    """
    Detailed recommendation for reducing emissions and cost.
    """
    id: str = Field(..., description="Unique identifier for the recommendation")
    priority: str = Field(..., description="Priority level (e.g., HIGH, MEDIUM, LOW)")
    service: str = Field(..., description="Cloud service involved")
    region: str = Field(..., description="Region where the service is deployed")
    action: str = Field(..., description="Recommended action to take")
    description: str = Field(..., description="Detailed description of the recommendation")
    estimatedImpact: EstimatedImpact = Field(..., description="Quantifiable impact of the recommendation")

class CloudEmissionsAnalysis(BaseModel):
    """
    Response model containing the analysis of cloud emissions and recommendations.
    """
    analysisId: str = Field(..., description="Unique identifier for the analysis")
    requestId: str = Field(..., description="ID of the original request")
    timestamp: datetime = Field(..., description="Timestamp when the analysis was generated")
    summary: str = Field(..., description="High-level summary of the findings")
    recommendations: List[RecommendationItem] = Field(..., description="List of actionable recommendations")
