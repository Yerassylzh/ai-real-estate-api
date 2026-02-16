"""Google Sheets service for fetching and parsing CSV data."""
import logging
import httpx
from fastapi import HTTPException, status
from app.config import Config

logger = logging.getLogger(__name__)


def build_sheets_url(sheet_id: str) -> str:
    """Build Google Sheets export URL."""
    return f"{Config.GOOGLE_SHEETS_BASE_URL}/{sheet_id}/export?format=csv"


async def fetch_sheet_csv(sheet_id: str) -> str:
    """
    Fetch Google Sheets data as CSV.
    
    Args:
        sheet_id: Google Sheets ID
        
    Returns:
        CSV formatted data
        
    Raises:
        HTTPException: If sheet cannot be fetched
    """
    logger.info(f"Fetching Google Sheet: {sheet_id}")
    
    try:
        csv_url = build_sheets_url(sheet_id)
        
        async with httpx.AsyncClient(timeout=Config.REQUEST_TIMEOUT, follow_redirects=True) as client:
            response = await client.get(csv_url)
            response.raise_for_status()
        
        logger.info(f"Successfully fetched sheet {sheet_id}")
        return response.text
        
    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error fetching sheet {sheet_id}: {e.response.status_code}")
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"Failed to fetch Google Sheet: {str(e)}"
        )
    except httpx.RequestError as e:
        logger.error(f"Request error fetching sheet {sheet_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error connecting to Google Sheets: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Unexpected error fetching sheet {sheet_id}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected error: {str(e)}"
        )
