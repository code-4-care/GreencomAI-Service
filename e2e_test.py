import json
import sys
import os
from unittest.mock import MagicMock, patch

# Mock external dependencies (openai, dotenv) to allow import even if packages aren't installed in the env
sys.modules["openai"] = MagicMock()
sys.modules["dotenv"] = MagicMock()

from fastapi.testclient import TestClient
from app.api.recommendations import router  # Import to ensure models are loaded
from app.main import app

# Sample Request Data
request_data = {
  "requestId": "req-e2e-123",
  "timestamp": "2025-12-18T10:00:00Z",
  "companyContext": {
    "companyId": "comp-001",
    "industry": "Tech",
    "cloudProvider": "AWS"
  },
  "data": {
    "period": { "month": "2025-01" },
    "totalEmissions": { "amount": 150.5, "unit": "Metric Tons CO2e" },
    "breakdown": [
      {
        "service": "AmazonEC2",
        "region": "us-east-1",
        "emissions": 120.5,
        "cost": 4500.00,
        "usageType": "Compute",
        "accountId": "123456789012"
      }
    ]
  }
}

# Real-looking AI Response (JSON string)
mock_ai_response_text = json.dumps({
  "analysisId": "analysis-generated-knn",
  "requestId": "req-e2e-123",
  "timestamp": "2025-12-18T10:00:05Z",
  "summary": "E2E Test Summary: Emissions are high due to EC2 usage.",
  "recommendations": [
    {
      "id": "rec-e2e-1",
      "priority": "HIGH",
      "service": "AmazonEC2",
      "region": "us-east-1",
      "action": "Switch to Graviton",
      "description": "Use Graviton instances for better efficiency.",
      "estimatedImpact": {
        "co2ReductionTons": 20.0,
        "costSavingsUsd": 500.0
      }
    }
  ]
})

def run_e2e_test():
    print("Starting End-to-End API Test...")

    # We patch the AzureOpenAIClient.chat_single method.
    # This allows us to test the Service logic (prompt creation, parsing) without calling real Azure.
    with patch("app.services.recommendation_cloud_service.AzureOpenAIClient") as MockClientClass:
        # Setup the mock instance
        mock_client_instance = MockClientClass.return_value
        mock_client_instance.chat_single.return_value = mock_ai_response_text

        client = TestClient(app)

        print("\n[1] Sending POST request to /recommendations/generate-recommendations")
        response = client.post(
            "/recommendations/generate-recommendations",
            json=request_data
        )

        print(f"\n[2] HTTP Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n[3] Response Validation Passed")
            print("--------------------------------------------------")
            print(json.dumps(data, indent=2))
            print("--------------------------------------------------")
            
            # Verify specific fields
            assert data["requestId"] == "req-e2e-123"
            assert data["summary"] == "E2E Test Summary: Emissions are high due to EC2 usage."
            assert len(data["recommendations"]) == 1
            print("\n[SUCCESS] E2E Flow Verified: API -> Service -> MockLLM -> Service -> API")
        else:
            print("\n[FAILURE] API Request Failed")
            print(response.text)

if __name__ == "__main__":
    run_e2e_test()
