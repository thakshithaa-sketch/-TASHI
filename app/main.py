from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="TASHI",
    description="Your adaptive learning and engineering companion.",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/health")
def health():
    return {
        "app": "TASHI",
        "status": "running",
        "version": app.version,
        "message": "TASHI's foundation is online.",
    }


@app.get("/")
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")
