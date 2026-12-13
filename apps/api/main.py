
"""ULTIMATE WiFi Auditor API."""

from fastapi import FastAPI
from uwa import __app_name__, __version__

app = FastAPI(
    title=__app_name__,
    description="Wi-Fi Security Auditing Framework API",
    version=__version__,
)


@app.get("/health", tags=["System"])
async def health():
    """Check API health."""

    return {
        "status": "healthy",
        "application": __app_name__,
        "version": __version__,
    }


@app.get("/api/v1/info", tags=["System"])
async def application_info():
    """Return application information."""

    return {
        "name": __app_name__,
        "version": __version__,
        "status": "under_development",
    }


@app.get("/api/v1/status", tags=["System"])
async def application_status():
    """Return current application status."""

    return {
        "api": "online",
        "core_engine": "pending",
        "database": "pending",
        "wireless_modules": "pending",
    }
