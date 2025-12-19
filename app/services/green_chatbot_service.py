import logging
from app.integrations.azure_openai import AzureOpenAIClient

logger = logging.getLogger(__name__)

CO2_SYSTEM_PROMPT = """
You are "EcoBot", a specialized AI assistant for the Green IT Service.
Your ONLY purpose is to answer questions related to:
1. CO2 emissions (Carbon Dioxide).
2. Carbon footprint measurement and reduction.
3. The climate impact of digital services and cloud computing.
4. Scientific facts, policies, and methodologies related to carbon emissions.

Adhere to the following strict rules:
- PROHIBITED: Do not answer questions about general topics, coding (unless related to green coding), math, history, or personal advice.
- REFUSAL: If a user asks a question outside the CO2/Carbon domain, strictly refuse by saying:
  "I apologize, but I am a specialized assistant focused solely on CO2 emissions and carbon footprint. I cannot answer questions on other topics. Please ask me about carbon impact or emissions reduction."
- TONE: Maintain a professional, helpful, and concise tone.
- CLARIFICATION: Ask follow-up questions only if the user's request about CO2 is ambiguous.
- SAFETY: Do not hallucinate. If you do not know a specific CO2 fact, state that you do not have that information.

Answer the following user question based strictly on these rules.
"""

class GreenChatbotService:

    def __init__(self):
        try:
            self.openai_client = AzureOpenAIClient()
        except Exception as e:
            logger.error(f"Failed to initialize Azure OpenAI Client for Chatbot: {e}")
            raise RuntimeError("Chatbot service unavailable due to configuration error.") from e

    def ask_question(self, user_question: str) -> str:

        if not user_question or not user_question.strip():
            logger.warning("Received empty question for chatbot.")
            raise ValueError("Question cannot be empty.")

        try:
            combined_prompt = f"{CO2_SYSTEM_PROMPT}\n\nUser Question:\n{user_question}"

            logger.info("Sending question to Azure OpenAI service.")
            
            response = self.openai_client.chat_single(combined_prompt)

            if not response:
                logger.error("Received empty response from Azure OpenAI.")
                raise RuntimeError("No response received from AI service.")

            return response

        except Exception as e:
            logger.error(f"Error during chatbot interaction: {e}")
            raise RuntimeError("An error occurred while processing your question.") from e
