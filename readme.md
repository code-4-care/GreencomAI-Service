GreencomAI-Service
AI-powered backend service for the Greencom project | Sofrecom Hackathon




Overview
GreencomAI-Service is the Python-based AI component of the Greencom project, developed as part of the Sofrecom Hackathon by the Code 4 Care team. The project explores the integration of cloud-based artificial intelligence capabilities into a software application through a dedicated backend service.

The service's technology stack brings together REST API development, generative AI, computer vision, document processing, vector storage and cloud data services.
Technology Stack
The following technologies are represented in the service's dependency file. The availability of individual features depends on the application implementation and the configured Azure resources.
Technology	Role in the AI stack
Python	AI service development and integration
FastAPI / Uvicorn	REST API framework and ASGI server
Azure OpenAI / OpenAI SDK	Large language model integration
Azure AI Vision	Image analysis capabilities
Azure AI Document Intelligence (Form Recognizer SDK)	Document analysis and information extraction
Azure Machine Learning SDK	Integration with Azure ML resources
ChromaDB	Vector storage and similarity search capabilities
Azure Cosmos DB	Cloud database integration
Azure Blob Storage	Cloud object storage integration
python-dotenv	Environment-based configuration
Pytest / HTTPX	Testing tools for Python services and HTTP APIs


AI Engineering Focus
The project provides a foundation for exploring the following AI engineering practices:
- Integrating large language models into Python applications.
- Connecting cloud AI services with a REST API backend.
- Processing image and document inputs through Azure AI services.
- Using vector databases as building blocks for semantic retrieval and retrieval-augmented generation (RAG).
- Separating AI processing from the main application to support modular development.
- Managing cloud configuration and credentials outside source code.
Azure AI Foundry (Microsoft Foundry) is a relevant platform for managing and deploying compatible Azure AI models. The dependency manifest indicates Azure OpenAI integration; it does not by itself establish a specific Foundry deployment or a complete RAG pipeline.
Repository Structure
GreencomAI-Service/
├── app/                 # Application source code
├── tests/               # Test files
├── requirements.txt     # Python dependencies
├── .gitignore
└── readme.md
Getting Started
Prerequisites
- Python 3 and pip (use a version compatible with the project's dependencies).
- Git.
- Access to the Azure resources required by the application.
1. Clone the repository
git clone https://github.com/code-4-care/GreencomAI-Service.git
cd GreencomAI-Service
git checkout develop
2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate
On Windows PowerShell:
.venv\Scripts\Activate.ps1
3. Install the dependencies
python -m pip install -r requirements.txt
4. Configure Azure resources
Review the configuration in app/ and set the environment variables required by the service. Depending on the configured integrations, these may include Azure endpoints, model deployment names, authentication credentials and storage settings.

Keep local credentials outside version control. Never commit API keys, access tokens or connection strings.
5. Run the service
Identify the module in app/ that defines the FastAPI application, then launch it with Uvicorn. For example, if app/main.py exposes a FastAPI instance named app:
python -m uvicorn app.main:app --reload
If enabled, the interactive OpenAPI documentation will be available at http://127.0.0.1:8000/docs.
6. Run tests
python -m pytest
Some tests may require configured Azure resources or test credentials.
Related Repositories
- Greencom — main application
- Code 4 Care — GitHub organization
Project Context
GreencomAI-Service was developed as a collaborative hackathon project. It demonstrates a software engineering approach to integrating AI services into a wider application architecture.

Project: Greencom
Event: Sofrecom Hackathon
Team: Code 4 Care
