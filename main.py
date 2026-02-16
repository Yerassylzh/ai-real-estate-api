"""
Real Estate Voice AI API
FastAPI backend service for Voiceflow real estate agent.
"""
import logging
from typing import Dict
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import Config
from app.models import InfoResponse
from app.routers import sheets, documents, calendar

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Validate configuration
Config.validate()

# Initialize FastAPI app
app = FastAPI(
    title="Real Estate Voice AI API",
    description="API for Voiceflow real estate agent",
    version="1.0.0"
)

# CORS - Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(sheets.router)
app.include_router(documents.router)
app.include_router(calendar.router)


@app.get("/", response_model=InfoResponse)
async def root() -> Dict[str, any]:
    """API information endpoint."""
    logger.info("Root endpoint accessed")
    return {
        "name": "Real Estate Voice AI API",
        "version": "1.0.0",
        "endpoints": [
            "/api/sheets",
            "/api/sheets/leads",
            "/api/document",
            "/api/calendar/book",
            "/api/calendar/events",
            "/api/calendar/cancel/{event_id}"
        ]
    }


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting Real Estate Voice AI API server")
    uvicorn.run(app, host="0.0.0.0", port=8000)
