"""Google Sheets service for appending lead data."""
import logging
import json
import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from app.config import Config
from app.models import LeadRequest, LeadResponse
from app.utils import format_timestamp

logger = logging.getLogger(__name__)

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']


def get_sheets_service():
    """
    Get authenticated Google Sheets service.
    Supports both local file and environment variable credentials.
    """
    try:
        # Production: Try environment variable first
        if Config.GOOGLE_CREDENTIALS_JSON:
            logger.info("Loading credentials from environment variable")
            credentials_info = json.loads(Config.GOOGLE_CREDENTIALS_JSON)
            credentials = service_account.Credentials.from_service_account_info(
                credentials_info,
                scopes=SCOPES
            )
        # Local development: Use file
        elif os.path.exists(Config.CALENDAR_CREDENTIALS_FILE):
            logger.info("Loading credentials from file")
            credentials = service_account.Credentials.from_service_account_file(
                Config.CALENDAR_CREDENTIALS_FILE,
                scopes=SCOPES
            )
        else:
            raise ValueError(
                "No credentials found. Set GOOGLE_CREDENTIALS_JSON environment variable "
                "or place service-account.json in credentials/ folder"
            )
        
        service = build('sheets', 'v4', credentials=credentials)
        return service
    except Exception as e:
        logger.error(f"Failed to initialize Sheets service: {str(e)}")
        raise


async def append_lead_to_sheet(sheet_id: str, lead: LeadRequest) -> LeadResponse:
    """
    Append lead data to Google Sheets.
    
    Args:
        sheet_id: Google Sheets ID
        lead: Lead data to append
        
    Returns:
        Response with success status
    """
    logger.info(f"Appending lead {lead.name} to sheet {sheet_id}")
    
    try:
        service = get_sheets_service()
        
        # Generate timestamp in configured timezone
        timestamp = format_timestamp()
        
        # Prepare row data (matching the columns in the image)
        row_data = [
            timestamp,
            lead.phone,
            lead.name,
            lead.email,
            lead.interest,
            lead.budget,
            lead.status,
            lead.summary
        ]
        
        # Append to sheet
        body = {
            'values': [row_data]
        }
        
        result = service.spreadsheets().values().append(
            spreadsheetId=sheet_id,
            range='A:H',  # Columns A through H
            valueInputOption='RAW',
            insertDataOption='INSERT_ROWS',
            body=body
        ).execute()
        
        updates = result.get('updates', {})
        updated_rows = updates.get('updatedRows', 0)
        
        logger.info(f"Successfully appended lead to sheet {sheet_id}")
        
        return LeadResponse(
            success=True,
            message=f"Lead {lead.name} added to sheet",
            row_number=updated_rows
        )
        
    except HttpError as e:
        logger.error(f"Google Sheets API error: {str(e)}")
        return LeadResponse(
            success=False,
            message=f"Failed to add lead: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Unexpected error appending lead: {str(e)}")
        return LeadResponse(
            success=False,
            message=f"An error occurred: {str(e)}"
        )
