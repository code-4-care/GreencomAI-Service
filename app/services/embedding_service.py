from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
            api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
            api_version=os.environ.get("AZURE_OPENAI_API_VERSION"),
            azure_endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT")
        )
deployment_name = os.environ.get("AZURE_OPENAI_DEPLOYMENT")

def create_embedding(text: str):
    response = client.embeddings.create(
        model=os.environ.get("AZURE_OPENAI_DEPLOYMENT"),
        input=text
    )
    return response['data'][0]['embedding']
