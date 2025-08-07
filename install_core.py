#!/usr/bin/env python3
"""
Quick installation script for core dependencies
"""

import subprocess
import sys
import os
from pathlib import Path

def install_core_deps():
    """Install core dependencies"""
    print("📦 Installing core dependencies...")
    
    core_packages = [
        "fastapi==0.104.1",
        "uvicorn==0.24.0", 
        "pydantic==2.5.0",
        "sqlalchemy==2.0.23",
        "pymongo==4.6.0",
        "python-dotenv==1.0.0",
        "requests==2.31.0",
        "openai==1.3.7",
        "numpy==1.24.3",
        "pandas==2.1.4",
        "transformers==4.36.0",
        "reportlab==4.0.7",
        "email-validator==2.1.0",
        "jinja2==3.1.2"
    ]
    
    for package in core_packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
            return False
    
    return True

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = ["uploads", "reports", "models", "static", "templates", "logs"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def create_env_file():
    """Create .env file"""
    print("🔧 Creating .env file...")
    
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
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("✅ Created .env file")

def main():
    """Main installation function"""
    print("🚀 AI Interview System - Core Installation")
    print("=" * 50)
    
    # Create directories
    create_directories()
    
    # Create .env file
    create_env_file()
    
    # Install core dependencies
    if install_core_deps():
        print("\n🎉 Core installation completed successfully!")
        print("\nNext steps:")
        print("1. Run: python run.py")
        print("2. Test MongoDB: python test_mongodb_connection.py")
        print("3. Test Conscious Avatar: python test_conscious_avatar.py")
        print("\nYour MongoDB Atlas is already configured and ready!")
    else:
        print("\n❌ Installation failed. Please check the error messages above.")

if __name__ == "__main__":
    main() 