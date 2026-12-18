"""Main FastAPI application entry point for HCL InterviewPro AI."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.database import init_db
from app.api.interview import router as interview_router
from app.api.mocktest import router as mocktest_router
from app.api.questions_analytics import questions_router, analytics_router

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="AI-powered interview simulator and mock test backend for HCL .NET Developer preparation.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/")
def root():
    return {
        "message": "HCL InterviewPro AI backend is running",
        "health": "/api/health",
        "docs": "/docs",
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "gemini_configured": bool(settings.gemini_api_key and settings.gemini_api_key != "your_gemini_api_key_here"),
    }


app.include_router(interview_router)
app.include_router(mocktest_router)
app.include_router(questions_router)
app.include_router(analytics_router)