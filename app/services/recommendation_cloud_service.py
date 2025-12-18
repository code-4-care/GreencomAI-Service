import json
import logging
from typing import Optional
from datetime import datetime

from app.models.CloudEmissionsRequest import CloudEmissionsRequest
from app.models.CloudEmissionsAnalysis import CloudEmissionsAnalysis
from app.integrations.azure_openai import AzureOpenAIClient

# Configure logging
logger = logging.getLogger(__name__)

class RecommendationCloudService:
    """
    Service to generate cloud emissions recommendations using AI.
    """

    def __init__(self):
        """
        Initialize the service with the Azure OpenAI client.
        """
        try:
            self.openai_client = AzureOpenAIClient()
        except Exception as e:
            logger.error(f"Failed to initialize AzureOpenAIClient: {e}")
            raise

    def generate_recommendations(self, request: CloudEmissionsRequest) -> CloudEmissionsAnalysis:
        """
        Generates recommendations based on the provided cloud emissions request.

        Args:
            request (CloudEmissionsRequest): The input request containing emissions data.

        Returns:
            CloudEmissionsAnalysis: The analysis result with recommendations.

        Raises:
            ValueError: If the AI response is invalid or cannot be parsed.
            RuntimeError: If the AI service fails.
        """
        try:
            # 1. Construct the prompt
            prompt = self._construct_prompt(request)

            # 2. Call AI Service
            logger.info(f"Sending request {request.requestId} to AI service.")
            response_text = self.openai_client.chat_single(prompt)

            if not response_text:
                raise RuntimeError("Received empty response from AI service.")

            # 3. Parse Response
            return self._parse_response(response_text)

        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            raise

    def _construct_prompt(self, request: CloudEmissionsRequest) -> str:
        """
        Constructs the AI prompt from the request model.
        """
        request_json = request.model_dump_json(indent=2)
        
        return f"""
You are an expert Cloud Sustainability Consultant. Analyze the following cloud emissions data and provide actionable recommendations to reduce carbon footprint and costs.

Input Data:
{request_json}

Your task is to:
1. Analyze the emissions drivers (services, regions, usage types).
2. Identify inefficiencies (e.g., legacy instance types, unoptimized storage, idle resources).
3. Generate specific recommendations with estimated impacts.

Output Format:
You must return ONLY a valid JSON object matching the following structure. Do not include markdown formatting (like ```json), explanations, or extra text outside the JSON.

{{
  "analysisId": "generated-unique-id",
  "requestId": "{request.requestId}",
  "timestamp": "{datetime.utcnow().isoformat()}Z",
  "summary": "Brief summary of findings...",
  "recommendations": [
    {{
      "id": "rec-001",
      "priority": "HIGH|MEDIUM|LOW",
      "service": "Service Name",
      "region": "Region",
      "action": "Action Title",
      "description": "Detailed description...",
      "estimatedImpact": {{
        "co2ReductionTons": 0.0,
        "costSavingsUsd": 0.0
      }}
    }}
  ]
}}
"""

    def _parse_response(self, response_text: str) -> CloudEmissionsAnalysis:
        """
        Parses the AI response string into a CloudEmissionsAnalysis object.
        """
        try:
            # Clean up potential markdown formatting if present
            clean_text = response_text.strip()
            if clean_text.startswith("```json"):
                clean_text = clean_text[7:]
            if clean_text.startswith("```"):
                clean_text = clean_text[3:]
            if clean_text.endswith("```"):
                clean_text = clean_text[:-3]
            
            clean_text = clean_text.strip()

            # Parse JSON
            data = json.loads(clean_text)
            
            # Validate with Pydantic
            analysis = CloudEmissionsAnalysis(**data)
            return analysis

        except json.JSONDecodeError as e:
            logger.error(f"Failed to decode JSON from AI response: {e}. Response was: {response_text}")
            raise ValueError("AI response was not valid JSON.") from e
        except Exception as e:
            logger.error(f"Failed to validate AI response model: {e}")
            raise ValueError("AI response did not match the expected schema.") from e
