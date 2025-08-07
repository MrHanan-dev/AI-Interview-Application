# AI Interview System - Setup Guide

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Email account (Gmail recommended)
- Webcam (for interview testing)

### 1. Clone and Setup

```bash
# Navigate to the project directory
cd ai-interview-system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
# Copy the example environment file
cp env_example.txt .env

# Edit the .env file with your credentials
# You'll need to update:
# - OPENAI_API_KEY
# - EMAIL_USERNAME and EMAIL_PASSWORD
# - Other configuration as needed
```

### 3. Database Setup

The system uses SQLite by default. For production, consider PostgreSQL:

```bash
# For PostgreSQL (optional)
# Install PostgreSQL and update DATABASE_URL in .env
```

### 4. Run the Application

```bash
# Start the server
python run.py

# Or directly with uvicorn
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access the Application

- **API Documentation**: http://localhost:8000/docs
- **Interactive Docs**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🔧 Configuration Details

### OpenAI API Setup

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create an account and get your API key
3. Add the key to your `.env` file:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

### Email Configuration

For Gmail:
1. Enable 2-factor authentication
2. Generate an App Password
3. Update your `.env` file:
   ```
   EMAIL_USERNAME=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password
   ```

### Computer Vision Setup

The system uses MediaPipe for computer vision. Models are downloaded automatically on first use.

## 📁 Project Structure

```
ai-interview-system/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── api/routes/             # API endpoints
│   ├── ai_services/            # AI/ML services
│   ├── computer_vision/        # CV analysis
│   ├── database/               # Database models
│   ├── email_service/          # Email automation
│   └── report_generator/       # PDF reports
├── frontend/                   # React dashboard (future)
├── uploads/                    # Uploaded files
├── reports/                    # Generated reports
├── models/                     # ML models
├── requirements.txt            # Python dependencies
├── run.py                      # Startup script
└── README.md                   # Project documentation
```

## 🧪 Testing the System

### 1. Test CV Analysis

```bash
# Upload a job description
curl -X POST "http://localhost:8000/api/v1/cv/upload-job-description" \
  -F "job_title=Software Engineer" \
  -F "job_description=We are looking for a Python developer..." \
  -F "requirements=Python, FastAPI, SQL" \
  -F "skills_required=Python, JavaScript, React"

# Upload CV files
curl -X POST "http://localhost:8000/api/v1/cv/upload-cvs" \
  -F "job_id=1" \
  -F "cv_files=@path/to/cv1.pdf" \
  -F "cv_files=@path/to/cv2.pdf"

# Analyze candidates
curl -X POST "http://localhost:8000/api/v1/cv/analyze-candidates" \
  -F "job_id=1" \
  -F "cv_file_paths=path/to/cv1.pdf" \
  -F "cv_file_paths=path/to/cv2.pdf"
```

### 2. Test Interview System

```bash
# Start an interview session
curl -X POST "http://localhost:8000/api/v1/interview/start" \
  -H "Content-Type: application/json" \
  -d '{
    "candidate_id": 1,
    "job_id": 1,
    "interview_type": "technical"
  }'
```

## 🔍 API Endpoints

### CV Analysis
- `POST /api/v1/cv/upload-job-description` - Upload job description
- `POST /api/v1/cv/upload-cvs` - Upload CV files
- `POST /api/v1/cv/analyze-candidates` - Analyze and rank candidates
- `GET /api/v1/cv/job/{job_id}` - Get job details
- `GET /api/v1/cv/jobs` - List all jobs

### Interview System
- `POST /api/v1/interview/start` - Start interview session
- `POST /api/v1/interview/process-response` - Process candidate response
- `GET /api/v1/interview/status/{interview_id}` - Get interview status

### Computer Vision
- `POST /api/v1/vision/analyze-frame` - Analyze video frame
- `GET /api/v1/vision/analytics/{interview_id}` - Get interview analytics

### Email Service
- `POST /api/v1/email/send-invitation` - Send interview invitation
- `POST /api/v1/email/send-bulk-invitations` - Send bulk invitations

### Reports
- `POST /api/v1/reports/generate-final` - Generate final report
- `GET /api/v1/reports/download/{report_id}` - Download report

## 🚨 Troubleshooting

### Common Issues

1. **OpenAI API Error**
   - Check your API key in `.env`
   - Ensure you have sufficient credits
   - Verify the API key is valid

2. **Email Sending Failed**
   - Check SMTP settings in `.env`
   - For Gmail, use App Password, not regular password
   - Enable "Less secure app access" or use App Password

3. **Computer Vision Not Working**
   - Install MediaPipe: `pip install mediapipe`
   - Ensure webcam is connected and accessible
   - Check camera permissions

4. **Database Errors**
   - Ensure SQLite file is writable
   - For PostgreSQL, check connection string
   - Run database migrations if needed

### Debug Mode

Enable debug mode in `.env`:
```
DEBUG=True
LOG_LEVEL=DEBUG
```

### Logs

Check application logs for detailed error information:
```bash
# View logs in real-time
tail -f logs/app.log
```

## 🔒 Security Considerations

1. **API Keys**: Never commit API keys to version control
2. **Environment Variables**: Use `.env` file for sensitive data
3. **HTTPS**: Use HTTPS in production
4. **Rate Limiting**: Implement rate limiting for API endpoints
5. **Input Validation**: Validate all user inputs

## 📈 Production Deployment

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables for Production

```bash
# Production settings
DEBUG=False
LOG_LEVEL=WARNING
DATABASE_URL=postgresql://user:password@host/db
SECRET_KEY=your-secure-secret-key
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review API documentation at `/docs`
- Create an issue on GitHub

## 📄 License

This project is licensed under the MIT License. 