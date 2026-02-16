"""Shared dependencies for FastAPI endpoints."""
import logging
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.config import Config

logger = logging.getLogger(__name__)
security = HTTPBearer()


async def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """
    Verify the Bearer token from request headers.
    
    Args:
        credentials: HTTP authorization credentials
        
    Returns:
        Validated token string
        
    Raises:
        HTTPException: If token is invalid
    """
    if credentials.credentials != Config.API_AUTH_TOKEN:
        logger.warning("Invalid authentication attempt")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return credentials.credentials
