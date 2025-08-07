#!/usr/bin/env python3
"""
Create Startup Scripts for AI Interview System
"""

import os
from pathlib import Path

def create_startup_script():
    """Create the main startup script"""
    startup_script = '''#!/usr/bin/env python3
"""
AI Interview System Startup Script
"""

import os
import sys
import uvicorn
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def main():
    """Start the AI Interview System"""
    print("Starting AI Interview System...")
    
    # Set environment variables
    os.environ.setdefault("HOST", "0.0.0.0")
    os.environ.setdefault("PORT", "8000")
    os.environ.setdefault("DEBUG", "True")
    
    # Create necessary directories
    directories = ["uploads", "reports", "logs", "models", "static", "templates"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"Directory ready: {directory}")
    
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
'''
    
    with open('start_server.py', 'w', encoding='utf-8') as f:
        f.write(startup_script)
    
    print("Created start_server.py")

def create_health_check():
    """Create health check script"""
    health_check = '''#!/usr/bin/env python3
"""
Quick Health Check for AI Interview System
"""

import requests
import sys

def check_health():
    """Check if the server is running and healthy"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("Server is healthy!")
            print(f"Status: {data.get('status', 'unknown')}")
            print(f"Services: {', '.join(data.get('services', []))}")
            return True
        else:
            print(f"Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("Cannot connect to server. Is it running?")
        return False
    except Exception as e:
        print(f"Error checking health: {e}")
        return False

if __name__ == "__main__":
    success = check_health()
    sys.exit(0 if success else 1)
'''
    
    with open('health_check.py', 'w', encoding='utf-8') as f:
        f.write(health_check)
    
    print("Created health_check.py")

def create_readme():
    """Create README file"""
    readme_content = '''# AI Interview System

## Quick Start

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

## Features

- **Conscious Avatar System** - Human-like AI with learning capabilities
- **MongoDB Atlas Integration** - Cloud database storage
- **Interview System** - AI-powered interview sessions
- **Advanced Analytics** - Interview performance analysis

## Project Structure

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

## Configuration

Edit `.env` file to configure:
- Database connections
- API keys
- Server settings
- Email configuration

## Testing

Run comprehensive tests:
```bash
python test_system.py
```

## Monitoring

- Check server health: `python health_check.py`
- View logs: `tail -f logs/ai_interview.log`
- Monitor MongoDB: Check Atlas dashboard

## Troubleshooting

1. **Server won't start:** Check if port 8000 is available
2. **Database errors:** Verify MongoDB Atlas connection
3. **Import errors:** Run `pip install -r requirements.txt`
4. **Permission errors:** Check file permissions

## Support

For issues or questions, check the logs in `logs/` directory.
'''
    
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print("Created README.md")

def main():
    """Create all startup scripts"""
    print("Creating startup scripts...")
    
    create_startup_script()
    create_health_check()
    create_readme()
    
    print("All startup scripts created successfully!")

if __name__ == "__main__":
    main() 