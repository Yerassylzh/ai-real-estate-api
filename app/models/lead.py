"""Lead data model for Google Sheets."""
from pydantic import BaseModel, Field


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
