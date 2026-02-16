"""Google Docs endpoints."""
from fastapi import APIRouter, Depends, Query
from app.dependencies import verify_token
from app.models import ErrorResponse, DocumentResponse
from app.services import fetch_document_text

router = APIRouter(prefix="/api", tags=["documents"])


@router.get("/document", response_model=DocumentResponse)
async def get_document_data(
    document_id: str = Query(..., description="Google Docs ID from the URL"),
    token: str = Depends(verify_token)
) -> DocumentResponse:
    """
    Retrieve Google Docs content as plain text.
    
    Args:
        document_id: The Google Docs ID
        token: Validated authentication token
    
    Returns:
        JSON response with document text
    """
    text_content = await fetch_document_text(document_id)
    return DocumentResponse(success=True, data=text_content)
