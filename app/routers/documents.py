"""Google Docs endpoints."""
from fastapi import APIRouter, Depends, Query
from fastapi.responses import PlainTextResponse
from app.dependencies import verify_token
from app.models import ErrorResponse
from app.services import fetch_document_text

router = APIRouter(prefix="/api", tags=["documents"])


@router.get(
    "/document",
    response_class=PlainTextResponse,
    responses={
        200: {"content": {"text/plain": {}}, "description": "Plain text content"},
        400: {"model": ErrorResponse},
        404: {"model": ErrorResponse}
    }
)
async def get_document_data(
    document_id: str = Query(..., description="Google Docs ID from the URL"),
    token: str = Depends(verify_token)
) -> PlainTextResponse:
    """
    Retrieve Google Docs content as plain text.
    
    Args:
        document_id: The Google Docs ID
        token: Validated authentication token
    
    Returns:
        Plain text content
    """
    text_content = await fetch_document_text(document_id)
    return PlainTextResponse(content=text_content, media_type="text/plain")
