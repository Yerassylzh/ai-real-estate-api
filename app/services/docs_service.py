"""Google Docs service for fetching text data."""
import logging
import httpx
from fastapi import HTTPException, status
from app.config import Config

logger = logging.getLogger(__name__)


def build_docs_url(document_id: str) -> str:
    """Build Google Docs export URL."""
    return f"{Config.GOOGLE_DOCS_BASE_URL}/{document_id}/export?format=txt"


async def fetch_document_text(document_id: str) -> str:
    """
    Fetch Google Docs content as plain text.
    
    Args:
        document_id: Google Docs ID
        
    Returns:
        Plain text content
        
    Raises:
        HTTPException: If document cannot be fetched
    """
    logger.info(f"Fetching Google Document: {document_id}")
    
    try:
        txt_url = build_docs_url(document_id)
        
        async with httpx.AsyncClient(timeout=Config.REQUEST_TIMEOUT, follow_redirects=True) as client:
            response = await client.get(txt_url)
            response.raise_for_status()
        
        logger.info(f"Successfully fetched document {document_id}")
        return response.text
        
    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error fetching document {document_id}: {e.response.status_code}")
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"Failed to fetch Google Document: {str(e)}"
        )
    except httpx.RequestError as e:
        logger.error(f"Request error fetching document {document_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error connecting to Google Docs: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Unexpected error fetching document {document_id}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected error: {str(e)}"
        )
