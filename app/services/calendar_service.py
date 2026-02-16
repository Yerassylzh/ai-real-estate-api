"""Google Calendar service for managing appointments."""
import logging
import json
import os
from datetime import timedelta
from typing import Optional
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from app.config import Config
from app.models import BookingRequest, BookingResponse, EventDetails
from app.utils import parse_datetime, now

logger = logging.getLogger(__name__)

SCOPES = ['https://www.googleapis.com/auth/calendar']


def get_calendar_service():
    """
    Get authenticated Google Calendar service.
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
        
        service = build('calendar', 'v3', credentials=credentials)
        return service
    except Exception as e:
        logger.error(f"Failed to initialize Calendar service: {str(e)}")
        raise


async def create_booking(booking: BookingRequest) -> BookingResponse:
    """
    Create a calendar booking.
    
    Args:
        booking: Booking request data
        
    Returns:
        Booking response with event details
    """
    logger.info(f"Creating booking for {booking.client_name} on {booking.date} at {booking.time}")
    
    try:
        service = get_calendar_service()
        
        # Parse date and time using timezone utility
        start_datetime = parse_datetime(booking.date, booking.time)
        end_datetime = start_datetime + timedelta(minutes=booking.duration_minutes)
        
        # Build event summary
        summary = f"Property Viewing - {booking.client_name}"
        
        # Build event description
        description_parts = [f"Client: {booking.client_name}"]
        if booking.client_phone:
            description_parts.append(f"Phone: {booking.client_phone}")
        if booking.property_address:
            description_parts.append(f"Property: {booking.property_address}")
        if booking.notes:
            description_parts.append(f"Notes: {booking.notes}")
        description = "\n".join(description_parts)
        
        # Create event (without attendees - service accounts can't invite)
        event = {
            'summary': summary,
            'location': booking.property_address or '',
            'description': description,
            'start': {
                'dateTime': start_datetime.isoformat(),
                'timeZone': Config.TIMEZONE,
            },
            'end': {
                'dateTime': end_datetime.isoformat(),
                'timeZone': Config.TIMEZONE,
            },
        }
        
        created_event = service.events().insert(
            calendarId=Config.CALENDAR_ID,
            body=event,
            sendUpdates='none'  # Don't send email notifications
        ).execute()
        
        logger.info(f"Successfully created booking: {created_event['id']}")
        
        return BookingResponse(
            success=True,
            message=f"Booking created successfully for {booking.client_name}",
            event_id=created_event['id'],
            event_link=created_event.get('htmlLink')
        )
        
    except HttpError as e:
        logger.error(f"Google Calendar API error: {str(e)}")
        return BookingResponse(
            success=False,
            message=f"Failed to create booking: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Unexpected error creating booking: {str(e)}")
        return BookingResponse(
            success=False,
            message=f"An error occurred: {str(e)}"
        )


async def get_upcoming_events(max_results: int = 10, days_ahead: int = 7) -> list:
    """
    Get upcoming calendar events with minimal info (start time and duration only).
    
    Args:
        max_results: Maximum number of events to return
        days_ahead: Number of days ahead to look
        
    Returns:
        List of event slots with start_time and duration
    """
    logger.info(f"Fetching upcoming events (max: {max_results}, days: {days_ahead})")
    
    try:
        service = get_calendar_service()
        
        # Get current time and time range in configured timezone
        current_time = now()
        time_max = current_time + timedelta(days=days_ahead)
        
        logger.info(f"Querying calendar from {current_time.isoformat()} to {time_max.isoformat()}")
        
        events_result = service.events().list(
            calendarId=Config.CALENDAR_ID,
            timeMin=current_time.isoformat(),
            timeMax=time_max.isoformat(),
            maxResults=max_results,
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        
        events = events_result.get('items', [])
        
        event_list = []
        for event in events:
            start_str = event['start'].get('dateTime', event['start'].get('date'))
            end_str = event['end'].get('dateTime', event['end'].get('date'))
            
            # Calculate duration in minutes
            from datetime import datetime
            start_dt = datetime.fromisoformat(start_str.replace('Z', '+00:00'))
            end_dt = datetime.fromisoformat(end_str.replace('Z', '+00:00'))
            duration = int((end_dt - start_dt).total_seconds() / 60)
            
            event_list.append({
                'start_time': start_str,
                'duration_minutes': duration
            })
        
        logger.info(f"Retrieved {len(event_list)} upcoming events")
        return event_list
        
    except Exception as e:
        logger.exception(f"Error fetching events: {str(e)}")
        return []


async def cancel_booking(event_id: str) -> BookingResponse:
    """
    Cancel a calendar booking.
    
    Args:
        event_id: Google Calendar event ID
        
    Returns:
        Cancellation response
    """
    logger.info(f"Cancelling booking: {event_id}")
    
    try:
        service = get_calendar_service()
        
        service.events().delete(
            calendarId=Config.CALENDAR_ID,
            eventId=event_id,
            sendUpdates='none'  # Don't send notifications
        ).execute()
        
        logger.info(f"Successfully cancelled booking: {event_id}")
        
        return BookingResponse(
            success=True,
            message="Booking cancelled successfully",
            event_id=event_id
        )
        
    except HttpError as e:
        logger.error(f"Google Calendar API error: {str(e)}")
        return BookingResponse(
            success=False,
            message=f"Failed to cancel booking: {str(e)}"
        )
    except Exception as e:
        logger.exception(f"Unexpected error cancelling booking: {str(e)}")
        return BookingResponse(
            success=False,
            message=f"An error occurred: {str(e)}"
        )

