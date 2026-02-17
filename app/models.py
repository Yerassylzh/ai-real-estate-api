"""Pydantic models for API requests and responses."""
from pydantic import BaseModel, Field
from app.utils.voiceflow import IntFromStr


class ErrorResponse(BaseModel):
    """Error response model."""
    detail: str = Field(..., description="Error message")


class InfoResponse(BaseModel):
    """API information response."""
    name: str
    version: str
    endpoints: list[str]


class BookingRequest(BaseModel):
    """Calendar booking request model."""
    date: str = Field(..., description="Booking date (YYYY-MM-DD)")
    time: str = Field(..., description="Booking time (HH:MM)")
    duration_minutes: IntFromStr = Field(60, description="Duration in minutes")
    client_name: str = Field(..., description="Client name")
    client_phone: str = Field(None, description="Client phone number (optional)")
    property_address: str = Field(None, description="Property address (optional)")
    notes: str = Field(None, description="Additional notes (optional)")


class BookingResponse(BaseModel):
    """Calendar booking response model."""
    success: bool
    message: str
    event_id: str = None
    event_link: str = None


class EventDetails(BaseModel):
    """Calendar event details."""
    event_id: str
    summary: str
    start_time: str
    end_time: str
    description: str = None
    location: str = None


class EventSlot(BaseModel):
    """Simplified event slot for availability checking."""
    start_time: str = Field(..., description="Event start time (ISO format)")
    duration_minutes: int = Field(..., description="Event duration in minutes")


class EventListResponse(BaseModel):
    """List of calendar events."""
    events: list[EventSlot]
    count: int


class LeadRequest(BaseModel):
    """Lead data to append to Google Sheets."""
    phone: str = Field(..., description="Phone number")
    name: str = Field(..., description="Client name")
    email: str = Field(..., description="Email address")
    interest: str = Field(..., description="Interest/Property slug")
    budget: str = Field(..., description="Budget")
    status: str = Field(..., description="Lead status")
    summary: str = Field(..., description="Summary/Notes")


class LeadResponse(BaseModel):
    """Response after adding lead."""
    success: bool
    message: str
    row_number: int = None


class SheetsResponse(BaseModel):
    """Response for sheets data retrieval."""
    success: bool
    data: str
    message: str = None


class DocumentResponse(BaseModel):
    """Response for document data retrieval."""
    success: bool
    data: str
    message: str = None
