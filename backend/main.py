from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
import os
from dotenv import load_dotenv

from api.routes import (
    cv_analysis,
    interview_system,
    dashboard,
    email_service,
    # computer_vision,  # Temporarily disabled due to missing mediapipe
    report_generator,
    conscious_avatar,
    mongodb
)
from database.database import engine, Base
from database.mongodb_database import initialize_mongodb, get_database_stats
from ai_services.config import settings

# Load environment variables
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting AI Interview System...")
    
    # Initialize SQLite database
    Base.metadata.create_all(bind=engine)
    print("✅ SQLite database initialized")
    
    # Initialize MongoDB Atlas
    if initialize_mongodb():
        print("✅ MongoDB Atlas initialized")
    else:
        print("⚠️  MongoDB Atlas initialization failed - using SQLite only")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down AI Interview System...")

# Create FastAPI app
app = FastAPI(
    title="AI Interview System",
    description="Advanced AI-powered interview platform with computer vision analytics",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(cv_analysis.router, prefix="/api/v1/cv-analysis", tags=["CV Analysis"])
app.include_router(interview_system.router, prefix="/api/v1/interview", tags=["Interview System"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])
app.include_router(email_service.router, prefix="/api/v1/email", tags=["Email Service"])
# app.include_router(computer_vision.router, prefix="/api/v1/vision", tags=["Computer Vision"])  # Temporarily disabled
app.include_router(report_generator.router, prefix="/api/v1/reports", tags=["Reports"])
app.include_router(conscious_avatar.router, prefix="/api/v1/conscious-avatar", tags=["Conscious Avatar"])
app.include_router(mongodb.router, prefix="/api/v1/mongodb", tags=["MongoDB"])

@app.get("/")
async def root():
    return {
        "message": "AI Interview System API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    # Get MongoDB stats
    mongodb_stats = get_database_stats()
    
    return {
        "status": "healthy", 
        "services": ["cv_analysis", "interview_system", "computer_vision", "conscious_avatar"],
        "mongodb": mongodb_stats
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 