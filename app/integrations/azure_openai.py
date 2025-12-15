import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

class AzureOpenAIClient:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
            api_version=os.environ.get("AZURE_OPENAI_API_VERSION"),
            azure_endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT")
        )
        self.deployment_name = os.environ.get("AZURE_OPENAI_DEPLOYMENT")

    def chat_single(self, text: str):
        messages = [{"role": "user", "content": text}]
        response = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=messages        )
        return response.choices[0].message.content

client = AzureOpenAIClient()
result = client.chat_single("Bonjour, peux-tu me résumer ce document ?")
print(result)
