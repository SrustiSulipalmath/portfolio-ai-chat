"""
Health check routes
"""
from fastapi import APIRouter
import os
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "api": "up",
            "openrouter": "configured" if os.getenv("OPENROUTER_API_KEY") else "missing"
        },
        "version": "1.0.0"
    }