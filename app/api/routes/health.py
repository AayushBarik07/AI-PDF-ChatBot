from datetime import datetime
from fastapi import APIRouter, Depends
from app.config import settings
from app.models.response_models import HealthCheckResponse
from app.api.dependencies import get_database
from app.services.pdf_service import pdf_service
from app.utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthCheckResponse)
async def health_check(db=Depends(get_database)):
    """Health check endpoint."""
    try:
        db_status = "connected" if db else "disconnected"
        pdf_service_status = await pdf_service.health_check()

        logger.debug(
            f"Health check - DB: {db_status}, PDF Service: {pdf_service_status}"
        )

        return HealthCheckResponse(
            status="healthy",
            environment=settings.ENVIRONMENT,
            timestamp=datetime.utcnow()
        )
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return HealthCheckResponse(
            status="unhealthy",
            environment=settings.ENVIRONMENT,
            timestamp=datetime.utcnow()
        )
