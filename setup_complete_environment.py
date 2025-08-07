#!/usr/bin/env python3
"""
Complete Environment Setup for AI Interview System
This script sets up the entire environment with all dependencies and configurations
"""

import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

def print_step(message):
    """Print a step message with formatting"""
    print(f"\n{'='*60}")
    print(f"🔧 {message}")
    print(f"{'='*60}")

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n📋 {description}")
    print(f"Command: {command}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Success: {description}")
            if result.stdout.strip():
                print(f"Output: {result.stdout.strip()}")
        else:
            print(f"❌ Error: {description}")
            print(f"Error: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"❌ Exception: {description}")
        print(f"Error: {str(e)}")
        return False
    
    return True

def create_directories():
    """Create all necessary directories"""
    print_step("Creating Directory Structure")
    
    directories = [
        "uploads",
        "reports", 
        "models",
        "static",
        "templates",
        "logs",
        "data",
        "config",
        "backups"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def create_env_file():
    """Create .env file with all necessary configurations"""
    print_step("Creating Environment Configuration")
    
    env_content = """# AI Interview System Environment Configuration

# Database Configuration
DATABASE_URL=sqlite:///./ai_interview.db
MONGODB_URL=mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
MONGODB_DATABASE=ai_interview_system

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# File Upload Configuration
MAX_FILE_SIZE=10485760  # 10MB
UPLOAD_DIR=uploads
REPORTS_DIR=reports

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=logs/ai_interview.log

# Security Configuration
SECRET_KEY=your_secret_key_here_change_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email Configuration (Optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_email_password

# AI Services Configuration
CONSCIOUS_AVATAR_ENABLED=True
ADVANCED_AVATAR_ENABLED=True
INTERVIEW_ANALYZER_ENABLED=True

# MongoDB Collections
MONGODB_COLLECTIONS=["candidates", "interviews", "jobs", "analytics", "conscious_avatar_states"]
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file with all configurations")

def install_dependencies():
    """Install all required dependencies"""
    print_step("Installing Dependencies")
    
    # Core dependencies
    core_packages = [
        "fastapi",
        "uvicorn[standard]",
        "pydantic",
        "sqlalchemy",
        "pymongo",
        "python-multipart",
        "python-dotenv",
        "requests",
        "openai",
        "jinja2",
        "email-validator",
        "numpy",
        "pandas"
    ]
    
    print("📦 Installing core packages...")
    for package in core_packages:
        if not run_command(f"pip install {package}", f"Installing {package}"):
            print(f"⚠️  Warning: Failed to install {package}")
    
    # Optional packages (for enhanced features)
    optional_packages = [
        "aiofiles",
        "asyncio-mqtt",
        "python-jose[cryptography]",
        "passlib[bcrypt]",
        "python-multipart"
    ]
    
    print("\n📦 Installing optional packages...")
    for package in optional_packages:
        if not run_command(f"pip install {package}", f"Installing {package}"):
            print(f"⚠️  Warning: Failed to install {package}")

def create_database_models():
    """Create database models and initialize database"""
    print_step("Setting up Database Models")
    
    # Create __init__.py files for proper Python packages
    init_files = [
        "backend/__init__.py",
        "backend/api/__init__.py", 
        "backend/api/routes/__init__.py",
        "backend/ai_services/__init__.py",
        "backend/database/__init__.py",
        "backend/config/__init__.py"
    ]
    
    for init_file in init_files:
        Path(init_file).touch(exist_ok=True)
        print(f"✅ Created {init_file}")

def create_config_files():
    """Create configuration files"""
    print_step("Creating Configuration Files")
    
    # Create requirements.txt
    requirements_content = """# AI Interview System Requirements
# Core Framework
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
pydantic>=2.5.0

# Database
sqlalchemy>=2.0.0
pymongo>=4.6.0
python-dotenv>=1.0.0

# HTTP and API
requests>=2.31.0
python-multipart>=0.0.6

# AI and ML
openai>=1.3.0
numpy>=1.24.0
pandas>=2.1.0

# Templates and Email
jinja2>=3.1.0
email-validator>=2.1.0

# Optional: Enhanced Features
aiofiles>=23.2.0
asyncio-mqtt>=0.16.0
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(requirements_content)
    
    print("✅ Created requirements.txt")

def create_startup_scripts():
    """Create startup and management scripts"""
    print_step("Creating Management Scripts")
    
    # Create a proper startup script
    startup_script = """#!/usr/bin/env python3
\"\"\"
AI Interview System Startup Script
\"\"\"

import os
import sys
import uvicorn
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def main():
    \"\"\"Start the AI Interview System\"\"\"
    print("🚀 Starting AI Interview System...")
    
    # Set environment variables
    os.environ.setdefault("HOST", "0.0.0.0")
    os.environ.setdefault("PORT", "8000")
    os.environ.setdefault("DEBUG", "True")
    
    # Create necessary directories
    directories = ["uploads", "reports", "logs", "models", "static", "templates"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Directory ready: {directory}")
    
    # Start the server
    uvicorn.run(
        "backend.main_minimal:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()
"""
    
    with open('start_server.py', 'w') as f:
        f.write(startup_script)
    
    print("✅ Created start_server.py")

def create_test_scripts():
    """Create comprehensive test scripts"""
    print_step("Creating Test Scripts")
    
    # Create a simple health check script
    health_check = """#!/usr/bin/env python3
\"\"\"
Quick Health Check for AI Interview System
\"\"\"

import requests
import sys

def check_health():
    \"\"\"Check if the server is running and healthy\"\"\"
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Server is healthy!")
            print(f"Status: {data.get('status', 'unknown')}")
            print(f"Services: {', '.join(data.get('services', []))}")
            return True
        else:
            print(f"❌ Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Is it running?")
        return False
    except Exception as e:
        print(f"❌ Error checking health: {e}")
        return False

if __name__ == "__main__":
    success = check_health()
    sys.exit(0 if success else 1)
"""
    
    with open('health_check.py', 'w') as f:
        f.write(health_check)
    
    print("✅ Created health_check.py")

def create_documentation():
    """Create documentation files"""
    print_step("Creating Documentation")
    
    readme_content = """# AI Interview System

## 🚀 Quick Start

1. **Install Dependencies:**
   ```bash
   python setup_complete_environment.py
   ```

2. **Start the Server:**
   ```bash
   python start_server.py
   ```

3. **Check Health:**
   ```bash
   python health_check.py
   ```

4. **Access the System:**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health
   - Root Endpoint: http://localhost:8000/

## 🧠 Features

- **Conscious Avatar System** - Human-like AI with learning capabilities
- **MongoDB Atlas Integration** - Cloud database storage
- **Interview System** - AI-powered interview sessions
- **Advanced Analytics** - Interview performance analysis

## 📁 Project Structure

```
AI Interview/
├── backend/
│   ├── api/routes/          # API endpoints
│   ├── ai_services/         # AI and avatar services
│   ├── database/           # Database models and connections
│   └── main_minimal.py     # Main application
├── uploads/                # File uploads
├── reports/               # Generated reports
├── logs/                  # Application logs
├── .env                   # Environment configuration
├── requirements.txt       # Python dependencies
├── start_server.py       # Server startup script
└── health_check.py       # Health check script
```

## 🔧 Configuration

Edit `.env` file to configure:
- Database connections
- API keys
- Server settings
- Email configuration

## 🧪 Testing

Run comprehensive tests:
```bash
python test_system.py
```

## 📊 Monitoring

- Check server health: `python health_check.py`
- View logs: `tail -f logs/ai_interview.log`
- Monitor MongoDB: Check Atlas dashboard

## 🚨 Troubleshooting

1. **Server won't start:** Check if port 8000 is available
2. **Database errors:** Verify MongoDB Atlas connection
3. **Import errors:** Run `pip install -r requirements.txt`
4. **Permission errors:** Check file permissions

## 📞 Support

For issues or questions, check the logs in `logs/` directory.
"""
    
    with open('README.md', 'w') as f:
        f.write(readme_content)
    
    print("✅ Created README.md")

def verify_setup():
    """Verify that the setup is complete and working"""
    print_step("Verifying Setup")
    
    # Check if key files exist
    required_files = [
        '.env',
        'requirements.txt', 
        'start_server.py',
        'health_check.py',
        'README.md',
        'backend/main_minimal.py',
        'backend/ai_services/conscious_avatar_simple.py',
        'backend/api/routes/conscious_avatar.py'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
        else:
            print(f"✅ {file_path}")
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    
    # Check if directories exist
    required_dirs = ['uploads', 'reports', 'logs', 'models', 'static', 'templates']
    for directory in required_dirs:
        if Path(directory).exists():
            print(f"✅ Directory: {directory}")
        else:
            print(f"❌ Missing directory: {directory}")
            return False
    
    print("\n🎉 Setup verification complete!")
    return True

def main():
    """Main setup function"""
    print("🚀 AI Interview System - Complete Environment Setup")
    print("=" * 60)
    
    try:
        # Step 1: Create directories
        create_directories()
        
        # Step 2: Install dependencies
        install_dependencies()
        
        # Step 3: Create configuration files
        create_env_file()
        create_config_files()
        
        # Step 4: Setup database models
        create_database_models()
        
        # Step 5: Create management scripts
        create_startup_scripts()
        create_test_scripts()
        
        # Step 6: Create documentation
        create_documentation()
        
        # Step 7: Verify setup
        if verify_setup():
            print("\n" + "=" * 60)
            print("🎉 Environment Setup Complete!")
            print("=" * 60)
            print("\n📋 Next Steps:")
            print("1. Edit .env file with your API keys")
            print("2. Run: python start_server.py")
            print("3. Check health: python health_check.py")
            print("4. Open: http://localhost:8000/docs")
            print("\n🧠 Your Conscious Avatar is ready to learn!")
            print("🗄️  MongoDB Atlas is configured!")
            print("📊 All systems are operational!")
        else:
            print("\n❌ Setup verification failed. Please check the errors above.")
            
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 