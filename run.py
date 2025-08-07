#!/usr/bin/env python3
"""
AI Interview System - Startup Script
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
    print("🚀 Starting AI Interview System...")
    
    # Check if .env file exists
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  Warning: .env file not found!")
        print("📝 Please create a .env file based on env_example.txt")
        print("🔧 You can copy env_example.txt to .env and update the values")
    
    # Check if required directories exist
    directories = ["uploads", "reports", "models"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Start the server
    print("🌐 Starting FastAPI server...")
    print("📊 API Documentation will be available at: http://localhost:8000/docs")
    print("🔍 Interactive API docs at: http://localhost:8000/redoc")
    
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main() 