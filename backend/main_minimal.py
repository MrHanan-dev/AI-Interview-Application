from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
import os
from dotenv import load_dotenv

# Only import the modules we have installed
from api.routes import (
    interview_system,
    conscious_avatar,
    mongodb,
    self_learning,
    cv_analysis,
    teams_integration
)
from database.database import engine, Base, create_tables
from database.mongodb_database import initialize_mongodb, get_database_stats

# Load environment variables
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting AI Interview System (Minimal)...")
    
    # Initialize SQLite database with tables
    create_tables()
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
    title="AI Interview System (Minimal)",
    description="AI-powered interview platform with MongoDB Atlas and Conscious Avatar",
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
app.mount("/static", StaticFiles(directory="../static"), name="static")

# Include only the core routers
app.include_router(interview_system.router, prefix="/api/v1/interview", tags=["Interview System"])
app.include_router(conscious_avatar.router, prefix="/api/v1/conscious-avatar", tags=["Conscious Avatar"])
app.include_router(mongodb.router, prefix="/api/v1/mongodb", tags=["MongoDB"])
app.include_router(self_learning.router, prefix="/api/v1/self-learning", tags=["Self-Learning AI"])
app.include_router(cv_analysis.router, prefix="/api/v1/cv-analysis", tags=["CV Analysis"])
app.include_router(teams_integration.router, prefix="/api/v1/teams", tags=["Teams Integration"])

@app.get("/")
async def root():
    return {
        "message": "AI Interview System API (Minimal)",
        "version": "1.0.0",
        "status": "running",
        "features": [
            "Interview System",
            "Conscious Avatar", 
            "MongoDB Atlas Integration",
            "Self-Learning AI"
        ]
    }

@app.get("/health")
async def health_check():
    # Get MongoDB stats
    mongodb_stats = get_database_stats()
    
    return {
        "status": "healthy", 
        "services": ["interview_system", "conscious_avatar", "mongodb", "self_learning", "cv_analysis"],
        "mongodb": mongodb_stats
    }

if __name__ == "__main__":
    uvicorn.run(
        "main_minimal:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 