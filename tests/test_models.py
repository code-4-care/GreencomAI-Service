import pytest
from pydantic import ValidationError
from app.models.CloudEmissionsRequest import CloudEmissionsRequest, CompanyContext, Period, EmissionsData, TotalEmissions, BreakdownItem
from app.models.CloudEmissionsAnalysis import CloudEmissionsAnalysis, RecommendationItem, EstimatedImpact

def test_cloud_emissions_request_valid():
    data = {
      "requestId": "req-1",
      "timestamp": "2025-12-18T10:00:00Z",
      "companyContext": {
        "companyId": "comp-1",
        "industry": "Tech",
        "cloudProvider": "AWS"
      },
      "data": {
        "period": { "month": "2025-01" },
        "totalEmissions": { "amount": 10.0, "unit": "Tons" },
        "breakdown": []
      }
    }
    request = CloudEmissionsRequest(**data)
    assert request.requestId == "req-1"
    assert request.companyContext.cloudProvider == "AWS"

def test_cloud_emissions_request_missing_field():
    data = {
        "requestId": "req-1",
    }
    with pytest.raises(ValidationError):
        CloudEmissionsRequest(**data)

def test_cloud_emissions_analysis_valid():
    data = {
        "analysisId": "analysis-1",
        "requestId": "req-1",
        "timestamp": "2025-12-18T10:05:00Z",
        "summary": "Summary",
        "recommendations": [
            {
                "id": "rec-1",
                "priority": "HIGH",
                "service": "EC2",
                "region": "us-east-1",
                "action": "Action",
                "description": "Description",
                "estimatedImpact": {
                    "co2ReductionTons": 1.0,
                    "costSavingsUsd": 10.0
                }
            }
        ]
    }
    analysis = CloudEmissionsAnalysis(**data)
    assert analysis.analysisId == "analysis-1"
    assert len(analysis.recommendations) == 1
    assert analysis.recommendations[0].estimatedImpact.co2ReductionTons == 1.0

def test_cloud_emissions_analysis_invalid():
    data = {
        "analysisId": "analysis-1",
        # ... valid fields ...
        "recommendations": [
            {
                # ... other fields ...
                "estimatedImpact": {
                    "co2ReductionTons": "invalid-number", 
                    "costSavingsUsd": 10.0
                }
            }
        ]
    }
    with pytest.raises(ValidationError):
        CloudEmissionsAnalysis(**data)
