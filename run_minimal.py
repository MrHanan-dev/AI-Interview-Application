#!/usr/bin/env python3
"""
AI Interview System - Minimal Startup Script
"""

import os
import sys
import uvicorn
from pathlib import Path

# Add the backend directory to Python path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

def main():
    """Main startup function"""
    print("🚀 Starting AI Interview System (Minimal)...")
    
    # Check if .env file exists
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  Warning: .env file not found!")
        print("📝 Creating .env file with default settings...")
        
        env_content = """# AI Interview System Environment Configuration

# MongoDB Atlas Configuration
MONGODB_URI=mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
MONGODB_DATABASE=ai_interview_system

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration
DATABASE_URL=sqlite:///./ai_interview.db

# Application Settings
DEBUG=True
LOG_LEVEL=INFO
SECRET_KEY=your-secret-key-here

# File Upload Settings
UPLOAD_DIR=uploads
MAX_FILE_SIZE=10485760

# AI Model Settings
BASE_MODEL=microsoft/DialoGPT-medium
MAX_TOKENS=1000
TEMPERATURE=0.7

# Conscious Avatar Settings
CONSCIOUSNESS_LEVEL=conscious
LEARNING_MODE=continuous
WORKING_MEMORY_SIZE=1000
LONG_TERM_MEMORY_SIZE=10000
CONSCIOUSNESS_STREAM_SIZE=10000
"""
        
        with open(env_file, "w") as f:
            f.write(env_content)
        
        print("✅ Created .env file")
    
    # Check if required directories exist
    directories = ["uploads", "reports", "models", "static", "templates", "logs"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Start the server
    print("🌐 Starting FastAPI server...")
    print("📊 API Documentation will be available at: http://localhost:8000/docs")
    print("🔍 Interactive API docs at: http://localhost:8000/redoc")
    print("🏥 Health check at: http://localhost:8000/health")
    
    uvicorn.run(
        "backend.main_minimal:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main() 