#!/usr/bin/env python3
"""
Setup script for AI Interview System
Installs dependencies and sets up the environment
"""

import subprocess
import sys
import os
from pathlib import Path

def install_dependencies():
    """Install Python dependencies"""
    print("📦 Installing Python dependencies...")
    
    try:
        # Install core dependencies first
        print("📦 Installing core dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_core.txt"])
        print("✅ Core dependencies installed successfully!")
        
        # Try to install additional dependencies (optional)
        try:
            print("📦 Installing additional dependencies...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ All dependencies installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"⚠️  Some optional dependencies failed to install: {e}")
            print("✅ Core system will work with installed dependencies")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing core dependencies: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = [
        "uploads",
        "reports", 
        "models",
        "static",
        "templates",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def create_env_file():
    """Create .env file if it doesn't exist"""
    print("🔧 Setting up environment...")
    
    env_file = Path(".env")
    if not env_file.exists():
        env_content = """# AI Interview System Environment Configuration

# MongoDB Atlas Configuration
MONGODB_URI=mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
MONGODB_DATABASE=ai_interview_system

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Email Configuration (Gmail)
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password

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

# Computer Vision Settings
FACE_DETECTION_CONFIDENCE=0.5
EMOTION_DETECTION_ENABLED=True
EYE_TRACKING_ENABLED=True

# Interview Settings
DEFAULT_INTERVIEW_DURATION=30
MAX_QUESTIONS_PER_INTERVIEW=10
MIN_RESPONSE_TIME=5

# Report Settings
REPORT_TEMPLATE_DIR=templates/reports
REPORT_OUTPUT_DIR=reports

# Security Settings
CORS_ORIGINS=*
RATE_LIMIT_PER_MINUTE=100
"""
        
        with open(env_file, "w") as f:
            f.write(env_content)
        
        print("✅ Created .env file")
        print("⚠️  Please edit .env file with your actual API keys and credentials")
    else:
        print("✅ .env file already exists")

def check_python_version():
    """Check Python version"""
    print("🐍 Checking Python version...")
    
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python version: {sys.version}")
        return True

def main():
    """Main setup function"""
    print("🚀 AI Interview System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Create directories
    create_directories()
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    if install_dependencies():
        print("\n🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("1. Edit .env file with your API keys")
        print("2. Run: python run.py")
        print("3. Test MongoDB: python test_mongodb_connection.py")
        print("4. Test Conscious Avatar: python test_conscious_avatar.py")
    else:
        print("\n❌ Setup failed. Please check the error messages above.")

if __name__ == "__main__":
    main() 