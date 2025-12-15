from app.integrations.azure_openai import AzureOpenAIClient



def test_llm():
    client = AzureOpenAIClient()
    print(client.chat(["hello world just check that if correct"]))