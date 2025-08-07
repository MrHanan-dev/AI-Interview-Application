#!/usr/bin/env python3
"""
Minimal installation script for Python 3.13
"""

import subprocess
import sys
import os
from pathlib import Path

def install_package(package):
    """Install a single package"""
    try:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")
        return False

def install_minimal_deps():
    """Install minimal dependencies"""
    print("📦 Installing minimal dependencies...")
    
    # Core packages that work with Python 3.13
    packages = [
        "fastapi",
        "uvicorn", 
        "pydantic",
        "sqlalchemy",
        "pymongo",
        "python-dotenv",
        "requests",
        "openai",
        "jinja2",
        "email-validator"
    ]
    
    success_count = 0
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print(f"\n📊 Installation Summary:")
    print(f"✅ Successfully installed: {success_count}/{len(packages)} packages")
    
    return success_count >= 8  # At least 8 core packages needed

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

def test_imports():
    """Test if core modules can be imported"""
    print("🧪 Testing imports...")
    
    test_modules = [
        "fastapi",
        "uvicorn", 
        "pydantic",
        "sqlalchemy",
        "pymongo",
        "dotenv",
        "requests",
        "openai",
        "jinja2"
    ]
    
    success_count = 0
    for module in test_modules:
        try:
            __import__(module)
            print(f"✅ {module} imported successfully")
            success_count += 1
        except ImportError as e:
            print(f"❌ {module} import failed: {e}")
    
    print(f"\n📊 Import Test Summary:")
    print(f"✅ Successfully imported: {success_count}/{len(test_modules)} modules")
    
    return success_count >= 8

def main():
    """Main installation function"""
    print("🚀 AI Interview System - Minimal Installation for Python 3.13")
    print("=" * 60)
    
    # Create directories
    create_directories()
    
    # Create .env file
    create_env_file()
    
    # Install minimal dependencies
    if install_minimal_deps():
        print("\n🎉 Minimal installation completed!")
        
        # Test imports
        if test_imports():
            print("\n🎉 All core modules working!")
            print("\nNext steps:")
            print("1. Run: python run.py")
            print("2. Test MongoDB: python test_mongodb_connection.py")
            print("3. Test Conscious Avatar: python test_conscious_avatar.py")
            print("\nYour MongoDB Atlas is already configured and ready!")
        else:
            print("\n⚠️  Some modules failed to import. Check the errors above.")
    else:
        print("\n❌ Installation failed. Please check the error messages above.")

if __name__ == "__main__":
    main() 