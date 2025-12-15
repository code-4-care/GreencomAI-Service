from app.integrations.azure_document_intelligence import AzureDocumentClient

class DocumentAnalyze:
    def __init__(self):
        self.azure_document_client = AzureDocumentClient()

    def analyze_document(self, document_path: str):
        return self.azure_document_client.analyze_document(document_path)
