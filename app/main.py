
import logging
import time
from pathlib import Path

from fastapi import Depends, FastAPI, Request
from starlette.exceptions import HTTPException

from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.logging import setup_logging

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db

# Initialise logging
setup_logging()

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    description="Your adaptive learning and engineering companion.",
    version=settings.app_version,
    debug=settings.debug,
)

logger.info("TASHI application initialised")

# Handle HTTP errors
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.status_code,
                "message": str(exc.detail),
            }
        },
        headers=exc.headers,
    )


# Handle invalid request data
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": 422,
                "message": "Invalid request data.",
            }
        },
    )


# Handle unexpected server errors
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": 500,
                "message": "An unexpected error occurred.",
            }
        },
    )

# Log every incoming HTTP request
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()

    try:
        response = await call_next(request)

    except Exception:
        duration = (time.perf_counter() - start_time) * 1000

        logger.exception(
            "Request failed: %s %s (%.2f ms)",
            request.method,
            request.url.path,
            duration,
        )
        raise

    duration = (time.perf_counter() - start_time) * 1000

    logger.info(
        "HTTP %s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration,
    )

    return response


# Serve frontend files
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# Health check endpoint
@app.get("/api/health")
def health():
    return {
        "app": settings.app_name,
        "status": "running",
        "version": settings.app_version,
        "environment": settings.app_env,
        "message": "TASHI's foundation is online.",
    }

# Database health check endpoint
@app.get("/api/db-health")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "database": settings.db_name,
        "status": "connected",
        "message": "TASHI successfully connected to MySQL.",
    }

# Dashboard endpoint
@app.get("/")
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")
