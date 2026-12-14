
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.resume import router as resume_router

# PostgreSQL database imports
from database import engine, Base
from models import Resume, JobMatch


# Create FastAPI application
app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered Resume Analysis and Job Matching",
    version="1.0.0"
)


# Create database tables automatically
Base.metadata.create_all(bind=engine)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register Resume API routes
app.include_router(
    resume_router,
    prefix="/api",
    tags=["Resume"]
)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Analyzer!",
        "status": "Backend is running successfully",
        "database": "PostgreSQL configured"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Database Connection Test API
@app.get("/database-status")
def database_status():
    try:
        with engine.connect() as connection:
            return {
                "database": "PostgreSQL",
                "status": "Connected successfully"
            }

    except Exception as e:
        return {
            "database": "PostgreSQL",
            "status": "Connection failed",
            "error": str(e)
        }
