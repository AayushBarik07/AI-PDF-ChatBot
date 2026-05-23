# 🤖 AI PDF Chatbot - FastAPI Backend

> A production-ready FastAPI backend for an AI-powered PDF chatbot that combines LLM capabilities with document understanding through RAG (Retrieval Augmented Generation).

## 📋 Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Project Status](#project-status)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Server](#running-the-server)
- [API Endpoints](#api-endpoints)
- [Progress Report](#progress-report)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

---

## 📖 Overview

The **AI PDF Chatbot** is a sophisticated backend service that enables intelligent conversations about PDF documents. Users can upload PDF files, and the system extracts content, processes it through a RAG pipeline, and answers questions using Claude AI with full document context.

### Key Capabilities:
- 📄 **PDF Processing**: Automatic extraction and parsing of PDF documents
- 🧠 **RAG System**: Retrieval-Augmented Generation for context-aware responses
- 💬 **Conversational AI**: Natural language understanding with Claude API
- 💾 **Persistent Storage**: MongoDB for conversation history and documents
- ⚡ **High Performance**: Async/await architecture for concurrent requests
- 🔒 **Enterprise Ready**: Clean architecture, logging, error handling

---

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | FastAPI | 0.104.1 |
| **Server** | Uvicorn | 0.24.0 |
| **Language** | Python | 3.9+ |
| **Database** | MongoDB | 5.0+ |
| **Database Driver** | Motor (Async) | 3.3.2 |
| **LLM** | Anthropic Claude | API v0.7.1 |
| **RAG Framework** | LangChain | 0.1.7 |
| **PDF Processing** | HealthOCR-Scan | External Service |
| **Configuration** | Pydantic Settings | 2.1.0 |
| **Logging** | JSON Logger | 2.0.7 |
| **CORS** | FastAPI CORS | Built-in |
| **HTTP Client** | HTTPX (Async) | 0.25.2 |

---

## 📊 Project Status

| Component | Status | Details |
|-----------|--------|---------|
| **Backend Structure** | ✅ Complete | Modular FastAPI architecture |
| **API Endpoints** | ✅ Complete | Health, Chat, Document management |
| **MongoDB Integration** | ✅ Complete | Async driver (Motor) configured |
| **RAG Pipeline** | ✅ Complete | LangChain + Claude setup |
| **Error Handling** | ✅ Complete | Custom exceptions & logging |
| **Configuration** | ✅ Complete | Environment-based settings |
| **Documentation** | ✅ Complete | Swagger UI & ReDoc available |
| **Frontend** | ⏳ Pending | React/Vue to be implemented |
| **Testing** | ⏳ Pending | Unit & integration tests needed |
| **Deployment** | ⏳ Pending | Docker & cloud deployment |

---

## ✨ Features

- **FastAPI**: Modern, fast web framework for building APIs
- **Async/Await**: Full async support for high concurrency
- **RAG Pipeline**: LangChain-based retrieval augmented generation with Claude API
- **PDF Processing**: Integration with HealthOCR-Scan service for document extraction
- **MongoDB**: Persistent storage for conversations and documents
- **CORS**: Pre-configured for frontend integration
- **Structured Logging**: JSON logging to console and file for production monitoring
- **Clean Architecture**: Modular, scalable project structure with separation of concerns
- **Environment Management**: Pydantic Settings with dotenv for secure configuration
- **Error Handling**: Custom exception classes with proper HTTP status codes
- **Dependency Injection**: FastAPI dependencies for loose coupling
- **File Upload**: Secure PDF upload with size validation

## Project Structure

```
app/
├── main.py                    # FastAPI entry point
├── config.py                  # Configuration & settings
├── api/
│   ├── routes/
│   │   ├── health.py          # Health check endpoints
│   │   ├── chat.py            # Chat/conversation endpoints
│   │   └── documents.py       # Document management endpoints
│   └── dependencies.py        # Dependency injection
├── services/
│   ├── chat_service.py        # Chat orchestration
│   ├── pdf_service.py         # PDF extraction integration
│   └── rag_service.py         # RAG pipeline
├── rag/
│   ├── retriever.py           # Vector retrieval
│   ├── embeddings.py          # Embedding setup
│   └── chains.py              # LangChain QA chains
├── models/
│   ├── request_models.py      # Request schemas
│   ├── response_models.py     # Response schemas
│   └── db_models.py           # Database models
├── utils/
│   ├── logger.py              # Logging configuration
│   ├── constants.py           # Constants
│   ├── exceptions.py          # Custom exceptions
│   └── logger.py              # Logging setup
└── uploads/                   # Uploaded files (temporary)
```

## Installation

1. **Clone/Setup the project**:

   ```bash
   cd "d:/Project/AI PDF Chatbot"
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:

   ```bash
   # Copy the example file
   cp .env.example .env

   # Edit .env and add your actual credentials:
   # - ANTHROPIC_API_KEY: Your Anthropic API key
   # - MONGODB_URL: Your MongoDB connection string
   # - PDF_SERVICE_URL: HealthOCR-Scan service URL (if using)
   ```

5. **Create required directories**:
   ```bash
   mkdir logs
   mkdir app/uploads
   ```

## Running the Server

**Development Mode** (with auto-reload):

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Production Mode**:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at: `http://localhost:8000`

### API Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Health Check

```
GET /health
```

Returns server status and basic health information.

### Chat Endpoints

```
POST /api/chat/message
```

Send a message to the chatbot. Requires conversation context.

```
POST /api/documents/upload
```

Upload a PDF document for processing.

### Document Management

```
GET /api/documents
```

List all documents in a conversation.

```
DELETE /api/documents/{document_id}
```

Delete a document from the system.

## Configuration

### Environment Variables

Key variables in `.env`:

- `ANTHROPIC_API_KEY`: Your Claude API key (required)
- `MONGODB_URL`: MongoDB connection string
- `MONGODB_DB_NAME`: Database name (default: pdf_chatbot)
- `PORT`: Server port (default: 8000)
- `ENVIRONMENT`: dev/staging/production
- `DEBUG`: Enable debug mode
- `CORS_ORIGINS`: Allowed frontend origins
- `MAX_UPLOAD_SIZE`: Max file size in bytes (default: 50MB)

### File Upload

- Upload folder: `app/uploads/`
- Max file size: Configurable via `MAX_UPLOAD_SIZE` env var
- Uploaded files are temporary and managed by the service

## Logging

Logs are written to:

- **Console**: Structured JSON output
- **File**: `logs/app.log`

Configure log level via `LOG_LEVEL` environment variable.

## Integration with HealthOCR-Scan

For PDF extraction capabilities, ensure the HealthOCR-Scan service is running:

```bash
cd ../HealthOCR-Scan
python -m uvicorn backend.src.main:app --port 8001
```

Update `PDF_SERVICE_URL` in your `.env` file to match.

## Database Setup

### MongoDB Local Setup

If using local MongoDB:

```bash
# Start MongoDB (if installed locally)
mongod
```

### MongoDB Cloud Setup

Use MongoDB Atlas:

1. Create a cluster at https://www.mongodb.com/cloud/atlas
2. Get connection string
3. Add to `.env`:
   ```
   MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
   ```

## Development Workflow

### Adding New Endpoints

1. Create route handler in `app/api/routes/`
2. Define Pydantic models in `app/models/`
3. Implement business logic in `app/services/`
4. Register router in `app/main.py`

### Adding New Services

1. Create service class in `app/services/`
2. Use dependency injection in routes
3. Add custom exceptions as needed
4. Log important events

### Database Queries

Use Motor (async MongoDB driver):

```python
from motor.motor_asyncio import AsyncIOMotorClient
# Client is available via dependency injection
```

## Testing

Create tests in `tests/` directory:

```bash
pytest tests/ -v
```

## Production Deployment

1. Use a production WSGI server (Gunicorn + Uvicorn):

   ```bash
   gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
   ```

2. Set appropriate environment variables:

   ```bash
   ENVIRONMENT=production
   DEBUG=False
   ```

3. Use a reverse proxy (Nginx) for SSL/TLS

4. Configure proper logging and monitoring

## Troubleshooting

### MongoDB Connection Issues

- Check `MONGODB_URL` in `.env`
- Ensure MongoDB is running
- Check network connectivity

### PDF Service Not Found

- Verify `PDF_SERVICE_URL` is correct
- Ensure HealthOCR-Scan service is running
- Check logs for timeout issues

### API Key Issues

- Verify `ANTHROPIC_API_KEY` is set correctly
- Check API key has proper permissions

### Port Already in Use

```bash
# Change PORT in .env or use:
uvicorn app.main:app --port 8001
```

## 📈 Progress Report

### Completed ✅
- [x] Project structure setup with clean architecture
- [x] FastAPI application initialization with CORS
- [x] Environment configuration with Pydantic Settings
- [x] MongoDB async driver (Motor) integration
- [x] API routes (health check, chat, documents)
- [x] Service layer for chat, PDF processing, RAG
- [x] RAG components (embeddings, retriever, chains)
- [x] Request/Response Pydantic models
- [x] Database models for MongoDB
- [x] Custom exception handling
- [x] JSON logging configuration
- [x] Requirements.txt with all dependencies
- [x] .env.example template
- [x] Comprehensive README documentation
- [x] .gitignore for safe repository

### In Progress 🔄
- [ ] Frontend development (React/Vue)
- [ ] Complete RAG pipeline testing
- [ ] Integration with vector store (Chroma/Pinecone)
- [ ] Unit and integration tests

### Pending ⏳
- [ ] Docker containerization
- [ ] Kubernetes deployment configuration
- [ ] CI/CD pipeline setup
- [ ] Performance optimization
- [ ] Security audit
- [ ] API rate limiting
- [ ] Authentication & authorization

### Known Limitations
- RAG pipeline requires vector store setup (Chroma/Pinecone)
- PDF extraction depends on HealthOCR-Scan service
- Currently no user authentication system
- No API rate limiting in place

---

## 🗺️ Roadmap

### Phase 1: Core Backend (Completed ✅)
- FastAPI setup and configuration
- MongoDB integration
- API route structure
- Service layer architecture
- RAG pipeline foundation

### Phase 2: Enhanced Features (Next)
- [ ] Vector store integration (Chroma/Pinecone)
- [ ] Complete RAG implementation
- [ ] User authentication & authorization
- [ ] API rate limiting
- [ ] Advanced error handling
- [ ] Request/response logging

### Phase 3: Frontend Development
- [ ] React/Vue frontend
- [ ] Chat interface UI
- [ ] Document upload interface
- [ ] Conversation history display
- [ ] Settings management

### Phase 4: Deployment & DevOps
- [ ] Docker containerization
- [ ] Docker Compose setup
- [ ] Kubernetes manifests
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Cloud deployment (AWS/GCP/Azure)

### Phase 5: Production Hardening
- [ ] Security audit & fixes
- [ ] Performance optimization
- [ ] Load testing
- [ ] Monitoring & alerting
- [ ] Backup & disaster recovery

---

