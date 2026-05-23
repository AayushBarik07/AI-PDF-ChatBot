import httpx
from typing import Optional
from app.config import settings
from app.utils.logger import get_logger
from app.utils.exceptions import PDFServiceException

logger = get_logger(__name__)


class PDFService:
    """Service for integrating with HealthOCR-Scan PDF extraction service."""

    def __init__(self):
        self.service_url = settings.PDF_SERVICE_URL
        self.timeout = settings.PDF_SERVICE_TIMEOUT

    async def extract_pdf(
        self,
        file_path: str,
        document_id: str
    ) -> dict:
        """
        Extract content from PDF using HealthOCR-Scan service.

        Args:
            file_path: Path to the PDF file
            document_id: Document identifier

        Returns:
            Extracted content dictionary
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                with open(file_path, "rb") as pdf_file:
                    files = {"file": pdf_file}
                    response = await client.post(
                        f"{self.service_url}/extract_from_doc",
                        files=files
                    )

                if response.status_code != 200:
                    raise PDFServiceException(
                        f"PDF extraction failed: {response.text}"
                    )

                data = response.json()
                logger.info(
                    f"Successfully extracted PDF: {document_id}, "
                    f"pages: {len(data.get('pages', []))}"
                )
                return data

        except httpx.RequestError as e:
            logger.error(f"PDF service request failed: {str(e)}")
            raise PDFServiceException(f"Service unavailable: {str(e)}")
        except Exception as e:
            logger.error(f"PDF extraction error: {str(e)}")
            raise PDFServiceException(str(e))

    async def health_check(self) -> bool:
        """Check if PDF service is available."""
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                response = await client.get(f"{self.service_url}/health")
                return response.status_code == 200
        except Exception as e:
            logger.warning(f"PDF service health check failed: {str(e)}")
            return False


pdf_service = PDFService()
