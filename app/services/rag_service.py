import chromadb
from app.services.embedding_service import create_embedding
from app.integrations.azure_openai import AzureOpenAIClient


client = chromadb.Client()
collection = client.create_collection("mes_documents")

ai = AzureOpenAIClient()

def answer_question(question : str):
    q_embedding = create_embedding(question)

    results = collection.query(query_embeddings=q_embedding, n_results=3)
    chunks = results.get("documents", [[]])[0]

    injection_prompt = """
Tu es un assistant scientifique spécialisé dans le CO2 (dioxyde de carbone). 
Réponds uniquement ave!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!c les informations liées au CO2 et uniquement avec le contexte fourni. 
Si la question n’a pas de réponse dans le contexte, répond : "Je ne sais pas". 
 Si l’utilisateur pose une question hors sujet (par exemple problème d’inscription, login, site, paiement ou autre sujet technique ou administratif), 
répond poliment et professionnellement : 
"Je suis spécialisé uniquement dans le CO2 et les informations scientifiques associées. 
Pour toute question technique ou problème lié au site, merci de contacter le support."
"""

    context = "\n".join(chunks) if chunks else ""
    prompt = f"Contexte : {context}\nQuestion : {question}\n{injection_prompt}"

    return ai.chat_single(prompt)


print(answer_question("combien co2 il va etre consommé avec mon machine accer"))