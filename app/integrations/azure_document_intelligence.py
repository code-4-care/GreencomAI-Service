import os
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential

class AzureDocumentClient:
    def __init__(self):
        self.client = DocumentAnalysisClient(
            endpoint=os.environ.get("AZURE_DOC_INTEL_ENDPOINT"),
            credential=AzureKeyCredential(os.environ.get("AZURE_DOC_KEY")),
        )

    def analyze_document(self, document_path: str):
        with open(document_path, "rb") as f:
            poller = self.client.begin_analyze_document(
                model_id="prebuilt-document",
                document=f
            )
            result = poller.result()
        return result
