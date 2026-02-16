"""Application configuration management."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration."""
    
    # API Settings
    API_AUTH_TOKEN: str = os.getenv("API_AUTH_TOKEN", "")
    
    # Google API URLs
    GOOGLE_SHEETS_BASE_URL: str = "https://docs.google.com/spreadsheets/d"
    GOOGLE_DOCS_BASE_URL: str = "https://docs.google.com/document/d"
    
    # Google Calendar Settings
    # For local: use file path
    # For production: use GOOGLE_CREDENTIALS_JSON env var with full JSON content
    CALENDAR_CREDENTIALS_FILE: str = os.getenv("CALENDAR_CREDENTIALS_FILE", "credentials/service-account.json")
    GOOGLE_CREDENTIALS_JSON: str = os.getenv("GOOGLE_CREDENTIALS_JSON", "")  # Full JSON content
    CALENDAR_ID: str = os.getenv("CALENDAR_ID", "primary")
    TIMEZONE: str = os.getenv("TIMEZONE", "UTC")  # Timezone for calendar events
    
    # Request Settings
    REQUEST_TIMEOUT: float = 30.0
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration."""
        if not cls.API_AUTH_TOKEN:
            raise ValueError("API_AUTH_TOKEN must be set in .env file")
