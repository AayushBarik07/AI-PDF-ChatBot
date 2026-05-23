from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.dependencies import connect_to_mongo, close_mongo_connection
from app.api.routes import health, chat, documents
from app.utils.logger import setup_logger, get_logger

logger = setup_logger(
    __name__,
    log_file=settings.LOG_FILE,
    log_level=settings.LOG_LEVEL
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up FastAPI application")
    await connect_to_mongo()
    yield
    logger.info("Shutting down FastAPI application")
    await close_mongo_connection()


app = FastAPI(
    title="AI PDF Chatbot API",
    description="Production-ready FastAPI backend for AI-powered PDF chatbot",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=settings.CORS_ALLOW_METHODS,
    allow_headers=settings.CORS_ALLOW_HEADERS,
)

app.include_router(health.router)
app.include_router(chat.router)
app.include_router(documents.router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI PDF Chatbot API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/api/version")
async def get_version():
    """Get API version."""
    return {
        "version": "1.0.0",
        "environment": settings.ENVIRONMENT
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
