"""Calendar endpoints."""
from fastapi import APIRouter, Depends, Query
from app.dependencies import verify_token
from app.models import BookingRequest, BookingResponse, EventListResponse
from app.services.calendar_service import create_booking, get_upcoming_events

router = APIRouter(prefix="/api/calendar", tags=["calendar"])


@router.post("/book", response_model=BookingResponse)
async def book_appointment(
    booking: BookingRequest,
    token: str = Depends(verify_token)
) -> BookingResponse:
    """
    Create a calendar booking.
    
    Args:
        booking: Booking details
        token: Validated authentication token
    
    Returns:
        Booking confirmation
    """
    return await create_booking(booking)


@router.get("/events", response_model=EventListResponse)
async def list_events(
    max_results: int = Query(10, description="Maximum number of events"),
    days_ahead: int = Query(7, description="Number of days to look ahead"),
    token: str = Depends(verify_token)
) -> EventListResponse:
    """
    Get upcoming calendar events (minimal info: time and duration only).
    
    Args:
        max_results: Maximum events to return
        days_ahead: Days ahead to query
        token: Validated authentication token
    
    Returns:
        List of event slots
    """
    events = await get_upcoming_events(max_results, days_ahead)
    return EventListResponse(events=events, count=len(events))
