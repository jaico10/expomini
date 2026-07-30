from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from backend.core.database import Base, engine, get_db
from backend.api import auth, routes, repositories
from backend.schemas.scan import ScanCreate, ScanOut, DashboardStats
from backend.crud.scan_crud import get_dashboard_stats, list_scans, create_scan
from backend.tasks import scan_repo_task

# ── Auto-create tables on startup (use Alembic in production) ──────────────
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Code Sentinel – Code Security Scanner",
    description="AI-powered SAST scanner using Groq LLaMA3 + GitHub API.",
    version="2.0.0",
)

# ── CORS ────────────────────────────────────────────────────────────────────
from backend.config import FRONTEND_URL

allowed_origins = [url.strip() for url in FRONTEND_URL.split(",") if url.strip()]
for default_url in ["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000"]:
    if default_url not in allowed_origins:
        allowed_origins.append(default_url)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(routes.router)
app.include_router(repositories.router)


# ──────────────────────────────────────────────────────────────────────────
# Helper
# ──────────────────────────────────────────────────────────────────────────

def extract_repo_name(url: str) -> str:
    parts = url.rstrip("/").split("/")
    return f"{parts[-2]}/{parts[-1]}" if len(parts) >= 2 else url


# ──────────────────────────────────────────────────────────────────────────
# Health check
# ──────────────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"status": "Backend running", "timestamp": datetime.utcnow().isoformat()}
