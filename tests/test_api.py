import pytest
import sys
import json
from unittest.mock import MagicMock, patch


sys.modules["openai"] = MagicMock()
sys.modules["dotenv"] = MagicMock()

from fastapi.testclient import TestClient
from app.main import app
from app.models.CloudEmissionsAnalysis import CloudEmissionsAnalysis

client = TestClient(app)



def test_generate_recommendations_endpoint_success():
    mock_analysis = CloudEmissionsAnalysis(
        analysisId="id-1",
        requestId="req-1",
        timestamp="2025-12-18T10:00:00Z",
        summary="Summary",
        recommendations=[]
    )
    
    with patch("app.api.recommendations.RecommendationCloudService") as MockService:
        instance = MockService.return_value
        instance.generate_recommendations.return_value = mock_analysis
        
        payload = {
            "requestId": "req-1",
            "timestamp": "2025-12-18T10:00:00Z",
            "companyContext": {"companyId": "c1", "industry": "i", "cloudProvider": "AWS"},
            "data": {"period": {"month": "2025-01"}, "totalEmissions": {"amount": 1, "unit": "t"}, "breakdown": []}
        }
        
        response = client.post("/recommendations/generate-recommendations", json=payload)
        assert response.status_code == 200
        assert response.json()["analysisId"] == "id-1"

def test_generate_recommendations_endpoint_validation_error():
    with patch("app.api.recommendations.RecommendationCloudService") as MockService:
        instance = MockService.return_value
        instance.generate_recommendations.side_effect = ValueError("Invalid input")
        
        payload = {
            "requestId": "req-1",
            "timestamp": "2025-12-18T10:00:00Z",
            "companyContext": {"companyId": "c1", "industry": "i", "cloudProvider": "AWS"},
            "data": {"period": {"month": "2025-01"}, "totalEmissions": {"amount": 1, "unit": "t"}, "breakdown": []}
        }
        
        response = client.post("/recommendations/generate-recommendations", json=payload)
        assert response.status_code == 400
        assert "Invalid input" in response.text


def test_chatbot_endpoint_success():
    with patch("app.api.chatbot.GreenChatbotService") as MockService:
        instance = MockService.return_value
        instance.ask_question.return_value = "Answer"
        
        response = client.post("/chatbot/ask", json={"question": "Q"})
        assert response.status_code == 200
        assert response.json()["response"] == "Answer"

def test_chatbot_endpoint_internal_error():
    with patch("app.api.chatbot.GreenChatbotService") as MockService:
        instance = MockService.return_value
        instance.ask_question.side_effect = RuntimeError("Service failure")
        
        response = client.post("/chatbot/ask", json={"question": "Q"})
        assert response.status_code == 500
