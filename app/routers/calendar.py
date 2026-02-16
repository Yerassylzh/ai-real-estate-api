"""Calendar booking endpoints."""
from fastapi import APIRouter, Depends, Query
from app.dependencies import verify_token
from app.models import BookingRequest, BookingResponse, EventListResponse
from app.services.calendar_service import create_booking, get_upcoming_events, cancel_booking

router = APIRouter(prefix="/api/calendar", tags=["calendar"])


@router.post("/book", response_model=BookingResponse)
async def book_appointment(
    booking: BookingRequest,
    token: str = Depends(verify_token)
) -> BookingResponse:
    """
    Create a calendar booking.
    
    Args:
        booking: Booking request data
        token: Validated authentication token
    
    Returns:
        Booking confirmation with event details
    """
    return await create_booking(booking)


@router.get("/events", response_model=EventListResponse)
async def list_events(
    max_results: int = Query(10, description="Maximum number of events to return"),
    days_ahead: int = Query(7, description="Number of days ahead to look"),
    token: str = Depends(verify_token)
) -> EventListResponse:
    """
    Get upcoming calendar events.
    
    Args:
        max_results: Maximum number of events
        days_ahead: Number of days ahead
        token: Validated authentication token
    
    Returns:
        List of upcoming events
    """
    events = await get_upcoming_events(max_results, days_ahead)
    return EventListResponse(events=events, count=len(events))


@router.delete("/cancel/{event_id}", response_model=BookingResponse)
async def cancel_appointment(
    event_id: str,
    token: str = Depends(verify_token)
) -> BookingResponse:
    """
    Cancel a calendar booking.
    
    Args:
        event_id: Google Calendar event ID
        token: Validated authentication token
    
    Returns:
        Cancellation confirmation
    """
    return await cancel_booking(event_id)
