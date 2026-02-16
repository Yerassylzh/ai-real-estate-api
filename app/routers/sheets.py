"""Google Sheets endpoints."""
from fastapi import APIRouter, Depends, Query
from app.dependencies import verify_token
from app.models import ErrorResponse, LeadRequest, LeadResponse, SheetsResponse
from app.services.sheets_service import fetch_sheet_csv
from app.services.sheets_write_service import append_lead_to_sheet

router = APIRouter(prefix="/api", tags=["sheets"])


@router.get("/sheets", response_model=SheetsResponse)
async def get_sheets_data(
    sheet_id: str = Query(..., description="Google Sheets ID from the URL"),
    token: str = Depends(verify_token)
) -> SheetsResponse:
    """
    Retrieve Google Sheets data as CSV format.
    
    Args:
        sheet_id: The Google Sheets ID
        token: Validated authentication token
    
    Returns:
        JSON response with CSV data
    """
    csv_data = await fetch_sheet_csv(sheet_id)
    return SheetsResponse(success=True, data=csv_data)


@router.post("/sheets/leads", response_model=LeadResponse)
async def add_lead(
    lead: LeadRequest,
    sheet_id: str = Query(..., description="Google Sheets ID"),
    token: str = Depends(verify_token)
) -> LeadResponse:
    """
    Append lead data to Google Sheets.
    
    Args:
        lead: Lead data to append
        sheet_id: Google Sheets ID
        token: Validated authentication token
    
    Returns:
        Success response
    """
    return await append_lead_to_sheet(sheet_id, lead)
