import pytest
import sys
import json
from unittest.mock import MagicMock, patch

sys.modules["openai"] = MagicMock()
sys.modules["dotenv"] = MagicMock()

from app.services.recommendation_cloud_service import RecommendationCloudService
from app.services.green_chatbot_service import GreenChatbotService
from app.models.CloudEmissionsRequest import CloudEmissionsRequest


def test_generate_recommendations_success():
    mock_response = json.dumps({
        "analysisId": "id-1",
        "requestId": "req-1",
        "timestamp": "2025-12-18T10:00:00Z",
        "summary": "Summary",
        "recommendations": []
    })
    
    with patch("app.services.recommendation_cloud_service.AzureOpenAIClient") as MockClient:
        instance = MockClient.return_value
        instance.chat_single.return_value = mock_response
        
        service = RecommendationCloudService()
        
        req = CloudEmissionsRequest(
            requestId="req-1",
            timestamp="2025-12-18T10:00:00Z",
            companyContext={"companyId": "c1", "industry": "i", "cloudProvider": "AWS"},
            data={"period": {"month": "2025-01"}, "totalEmissions": {"amount": 1, "unit": "t"}, "breakdown": []}
        )
        
        result = service.generate_recommendations(req)
        assert result.analysisId == "id-1"

def test_generate_recommendations_invalid_json():
    with patch("app.services.recommendation_cloud_service.AzureOpenAIClient") as MockClient:
        instance = MockClient.return_value
        instance.chat_single.return_value = "Not JSON"
        
        service = RecommendationCloudService()
        req = CloudEmissionsRequest(
             requestId="req-1",
            timestamp="2025-12-18T10:00:00Z",
            companyContext={"companyId": "c1", "industry": "i", "cloudProvider": "AWS"},
            data={"period": {"month": "2025-01"}, "totalEmissions": {"amount": 1, "unit": "t"}, "breakdown": []}
        )
        
        with pytest.raises(ValueError, match="AI response was not valid JSON"):
            service.generate_recommendations(req)


def test_ask_question_success():
    with patch("app.services.green_chatbot_service.AzureOpenAIClient") as MockClient:
        instance = MockClient.return_value
        instance.chat_single.return_value = "Answer"
        
        service = GreenChatbotService()
        response = service.ask_question("Question")
        assert response == "Answer"

def test_ask_question_empty():
    with patch("app.services.green_chatbot_service.AzureOpenAIClient") as MockClient:
        service = GreenChatbotService()
        with pytest.raises(ValueError, match="Question cannot be empty"):
            service.ask_question("   ")
