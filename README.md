# 🤖 AI Interview System

<div align="center">

![AI Interview System](https://img.shields.io/badge/AI-Interview%20System-blue?style=for-the-badge&logo=robot)
![Next.js](https://img.shields.io/badge/Next.js-14-black?style=for-the-badge&logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green?style=for-the-badge&logo=fastapi)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue?style=for-the-badge&logo=typescript)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)

**Revolutionary AI-powered interview platform that automates the entire hiring process from CV analysis to final candidate selection with human-like AI avatars.**

[![Demo Video](https://img.shields.io/badge/Watch-Demo%20Video-red?style=for-the-badge&logo=youtube)](https://youtube.com/watch?v=YOUR_VIDEO_ID)
[![Live Demo](https://img.shields.io/badge/Live-Demo-green?style=for-the-badge&logo=globe)](https://your-demo-url.com)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)](https://python.org)
[![Node.js](https://img.shields.io/badge/Node.js-18+-green?style=for-the-badge&logo=node.js)](https://nodejs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-14-black?style=for-the-badge&logo=next.js)](https://nextjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue?style=for-the-badge&logo=typescript)](https://typescriptlang.org)

</div>

---
## Video of Application running



https://github.com/user-attachments/assets/bc265221-cfd5-4ce7-a473-76dbb9e5065b



## 🎯 Overview

The AI Interview System is a comprehensive recruitment platform that leverages advanced artificial intelligence to revolutionize the hiring process. From processing hundreds of CVs to conducting human-like interviews with AI avatars, this system provides end-to-end automation with intelligent decision-making capabilities.

### 🌟 Key Features

- **🤖 Human-like AI Avatars** - Conscious AI with emotional intelligence and learning capabilities
- **📄 Advanced CV Analysis** - Process 500+ CVs with AI-powered screening and ranking
- **🎥 Virtual Interviews** - Conduct realistic interviews with video/audio integration
- **📊 Real-time Analytics** - Comprehensive performance metrics and behavioral analysis
- **📧 Automated Communication** - Teams integration and email automation
- **📋 Professional Reports** - Generate detailed PDF reports with selection reasoning
- **👁️ Computer Vision** - Real-time behavioral analysis and emotion detection

---

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   AI Services   │
│   (Next.js)     │◄──►│   (FastAPI)     │◄──►│   (OpenAI/CV)   │
│                 │    │                 │    │                 │
│ • Dashboard     │    │ • REST APIs     │    │ • GPT-4         │
│ • Upload Forms  │    │ • Database      │    │ • Computer Vision│
│ • Analytics     │    │ • Email Service │    │ • NLP Processing│
│ • Reports       │    │ • PDF Gen       │    │ • Emotion Det.  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 🚀 Quick Start

### 📋 Prerequisites

| Requirement | Version | Installation |
|-------------|---------|--------------|
| **Node.js** | 18+ | [Download](https://nodejs.org/) |
| **npm** | Latest | Comes with Node.js |
| **Python** | 3.8+ | [Download](https://python.org/) |
| **Git** | Latest | [Download](https://git-scm.com/) |
| **PostgreSQL** | 12+ | [Download](https://postgresql.org/) (Optional) |

### 🔧 System Requirements

- **RAM**: Minimum 4GB, Recommended 8GB+
- **Storage**: 2GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+
- **Browser**: Chrome 90+, Firefox 88+, Safari 14+

### 1. Clone the Repository

```bash
# Clone the repository
git clone https://github.com/yourusername/ai-interview-system.git

# Navigate to project directory
cd ai-interview-system

# Verify the structure
ls -la
```

### 2. Backend Setup

#### Option A: Automated Setup (Recommended)

```bash
# Run the automated setup script
python setup_complete_environment.py

# This script will:
# - Create virtual environment
# - Install all dependencies
# - Set up environment variables
# - Initialize databases
# - Run health checks
```

#### Option B: Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Upgrade pip
python -m pip install --upgrade pip

# Install Python dependencies
pip install -r requirements.txt

# Install additional dependencies for development
pip install -r requirements_core.txt

# Set up environment variables
cp env_example.txt .env
# Edit .env with your API keys and configuration
```

### 3. Frontend Setup

#### Option A: Automated Setup (Windows)

```bash
# Navigate to frontend directory
cd ai-interview-app

# Run Windows setup script
setup.bat
```

#### Option B: Automated Setup (macOS/Linux)

```bash
# Navigate to frontend directory
cd ai-interview-app

# Make script executable
chmod +x setup.sh

# Run setup script
./setup.sh
```

#### Option C: Manual Setup

```bash
# Navigate to frontend directory
cd ai-interview-app

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local
# Edit .env.local with your backend URL

# Build the application
npm run build
```

### 4. Environment Configuration

#### Backend Environment (.env)

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here

# Email Configuration (Gmail)
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your-email@gmail.com
EMAIL_PASSWORD=your-app-password

# Database Configuration
DATABASE_URL=sqlite:///./ai_interview.db
# For PostgreSQL: postgresql://user:password@localhost/db

# MongoDB Atlas Configuration
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
MONGODB_DATABASE=ai_interview_system

# Application Settings
DEBUG=True
LOG_LEVEL=INFO
SECRET_KEY=your-secret-key-here
```

#### Frontend Environment (.env.local)

```env
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000

# Optional: Analytics
NEXT_PUBLIC_GA_ID=your-google-analytics-id
```

### 5. Database Setup

#### SQLite (Default - No setup required)
The application uses SQLite by default, which requires no additional setup.

#### PostgreSQL (Optional)

```bash
# Install PostgreSQL
# Ubuntu/Debian:
sudo apt-get install postgresql postgresql-contrib

# macOS:
brew install postgresql

# Windows: Download from postgresql.org

# Create database
createdb ai_interview_db

# Update .env file
DATABASE_URL=postgresql://username:password@localhost/ai_interview_db
```

### 6. Start the Application

#### Development Mode

```bash
# Terminal 1: Start backend server
python run.py
# or
python main.py

# Terminal 2: Start frontend development server
cd ai-interview-app
npm run dev
```

#### Production Mode

```bash
# Build frontend
cd ai-interview-app
npm run build

# Start production server
npm start

# Backend (in another terminal)
python run.py
```

### 7. Access the Application

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend Dashboard** | http://localhost:3000 | Main application interface |
| **Backend API Docs** | http://localhost:8000/docs | Interactive API documentation |
| **Alternative API Docs** | http://localhost:8000/redoc | Alternative API documentation |
| **Health Check** | http://localhost:8000/health | System health status |
| **Root API** | http://localhost:8000/ | API root endpoint |

### 8. Verify Installation

```bash
# Check backend health
curl http://localhost:8000/health

# Check frontend
curl http://localhost:3000

# Run comprehensive tests
python test_system.py
```

### 🚨 Troubleshooting

#### Common Issues

1. **Port Already in Use**
   ```bash
   # Check what's using the port
   lsof -i :8000  # macOS/Linux
   netstat -ano | findstr :8000  # Windows
   
   # Kill the process
   kill -9 <PID>
   ```

2. **Node.js Version Issues**
   ```bash
   # Check Node.js version
   node --version
   
   # Use nvm to switch versions
   nvm use 18
   ```

3. **Python Virtual Environment Issues**
   ```bash
   # Recreate virtual environment
   rm -rf venv
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

4. **Database Connection Issues**
   ```bash
   # Test database connection
   python test_mongodb_connection.py
   
   # Recreate database
   python recreate_db.py
   ```

---

## 📋 Complete Workflow

### 🎯 Step-by-Step Process

#### 1. **Job Description Creation**
```bash
# Access the application
http://localhost:3000

# Navigate to Job Description step
# Fill in the form with:
- Job Title: "Senior Software Engineer"
- Company: "Tech Corp"
- Description: "We are looking for..."
- Requirements: ["Python", "FastAPI", "React"]
- Skills: ["JavaScript", "TypeScript", "SQL"]
- Experience Level: "3-5 years"
- Location: "Remote"
- Salary Range: "$80,000 - $120,000"
```

#### 2. **CV Upload & Analysis**
```bash
# Upload CV files (supports multiple formats)
- PDF files (.pdf)
- Word documents (.doc, .docx)
- Text files (.txt)

# AI Analysis Process:
1. File validation and security check
2. Text extraction and parsing
3. Skills and experience extraction
4. Candidate scoring and ranking
5. Top 100 candidates shortlisting
```

#### 3. **AI Screening**
```bash
# Automated screening process:
- Semantic matching with job requirements
- Skills-based filtering
- Experience level assessment
- Education verification
- Location compatibility check
- Salary expectation matching
```

#### 4. **Interview Scheduling**
```bash
# Teams Integration:
- Automated meeting creation
- Calendar integration
- Email invitations
- Reminder system
- Bulk scheduling for multiple candidates

# Example Teams meeting creation:
POST /api/v1/teams/create-meeting
{
  "candidate_id": "123",
  "interview_date": "2024-01-15",
  "interview_time": "14:00",
  "duration": 30
}
```

#### 5. **Virtual Interviews**
```bash
# Interview Process:
1. AI Avatar initialization
2. Real-time video/audio processing
3. Dynamic question generation
4. Behavioral analysis
5. Response evaluation
6. Score calculation

# Example interview flow:
- Greeting and introduction
- Technical questions based on job requirements
- Behavioral questions
- Problem-solving scenarios
- Cultural fit assessment
- Closing and feedback
```

#### 6. **Final Selection**
```bash
# Selection Criteria:
- Technical skills score (40%)
- Communication skills (25%)
- Problem-solving ability (20%)
- Cultural fit (15%)

# Top 3 candidates selected with:
- Detailed reasoning
- Performance metrics
- Comparative analysis
- Recommendation summary
```

#### 7. **Report Generation**
```bash
# PDF Report includes:
- Executive summary
- Candidate profiles
- Interview transcripts
- Performance metrics
- Selection reasoning
- Next steps recommendations

# Email delivery:
- Automated PDF generation
- Professional formatting
- Stakeholder distribution
- Follow-up scheduling
```

### 🔄 API Workflow Example

```bash
# 1. Create Job Description
curl -X POST "http://localhost:8000/api/v1/cv-analysis/upload-job-description" \
  -F "job_title=Software Engineer" \
  -F "job_description=We are looking for..." \
  -F "requirements=Python, FastAPI, SQL"

# 2. Upload CVs
curl -X POST "http://localhost:8000/api/v1/cv-analysis/upload-cvs" \
  -F "job_id=1" \
  -F "cv_files=@candidate1.pdf" \
  -F "cv_files=@candidate2.pdf"

# 3. Analyze Candidates
curl -X POST "http://localhost:8000/api/v1/cv-analysis/analyze-candidates" \
  -F "job_id=1"

# 4. Start Interview
curl -X POST "http://localhost:8000/api/v1/interview/start" \
  -F "candidate_id=1" \
  -F "job_id=1" \
  -F "interview_type=technical"

# 5. Process Interview Response
curl -X POST "http://localhost:8000/api/v1/interview/process-response" \
  -F "interview_id=1" \
  -F "response_text=My experience with Python..."

# 6. End Interview
curl -X POST "http://localhost:8000/api/v1/interview/end" \
  -F "interview_id=1"

# 7. Generate Report
curl -X POST "http://localhost:8000/api/v1/reports/generate-final" \
  -F "interview_id=1"
```

---

## 🛠️ Technology Stack

### 📊 Language Distribution

```mermaid
pie title Programming Languages Used
    "TypeScript/JavaScript" : 45
    "Python" : 40
    "CSS/SCSS" : 10
    "HTML" : 3
    "JSON" : 2
```

### 🏗️ Architecture Overview

```mermaid
graph TB
    subgraph "Frontend Layer"
        A[Next.js 14] --> B[TypeScript]
        B --> C[React 18]
        C --> D[Tailwind CSS]
        D --> E[Framer Motion]
    end
    
    subgraph "Backend Layer"
        F[FastAPI] --> G[Python 3.8+]
        G --> H[SQLAlchemy]
        H --> I[PostgreSQL/SQLite]
        G --> J[MongoDB Atlas]
    end
    
    subgraph "AI Services"
        K[OpenAI GPT-4] --> L[NLP Processing]
        M[Computer Vision] --> N[Emotion Detection]
        O[spaCy] --> P[Text Analysis]
        Q[scikit-learn] --> R[ML Algorithms]
    end
    
    subgraph "External APIs"
        S[Microsoft Teams] --> T[Meeting Creation]
        U[Email Services] --> V[Communication]
        W[PDF Generation] --> X[Report Creation]
    end
    
    A --> F
    F --> K
    F --> M
    F --> S
    F --> U
    F --> W
```

### 📁 Project Structure

```
AI Interview System/
├── 📁 ai-interview-app/          # Frontend Application
│   ├── 📁 app/                   # Next.js App Router
│   │   ├── 📄 page.tsx          # Main application page
│   │   ├── 📄 layout.tsx        # Root layout
│   │   └── 📄 globals.css       # Global styles
│   ├── 📁 components/           # React Components
│   │   ├── 📄 Dashboard.tsx     # Main dashboard
│   │   ├── 📄 CVUpload.tsx      # CV upload component
│   │   ├── 📄 InterviewRoom.tsx # Interview interface
│   │   ├── 📄 ResultsReport.tsx # Results display
│   │   └── 📄 ...               # Other components
│   ├── 📁 lib/                  # Utilities & API
│   │   └── 📄 api.ts           # API service layer
│   ├── 📄 package.json         # Dependencies
│   ├── 📄 tsconfig.json        # TypeScript config
│   └── 📄 tailwind.config.js   # Tailwind CSS config
├── 📁 backend/                  # Backend Application
│   ├── 📁 api/routes/          # API Endpoints
│   │   ├── 📄 cv_analysis.py   # CV processing APIs
│   │   ├── 📄 interview_system.py # Interview APIs
│   │   ├── 📄 conscious_avatar.py # AI avatar APIs
│   │   └── 📄 ...              # Other route files
│   ├── 📁 ai_services/         # AI & ML Services
│   │   ├── 📄 cv_analyzer.py   # CV analysis engine
│   │   ├── 📄 conscious_avatar.py # AI avatar system
│   │   ├── 📄 interview_avatar.py # Interview AI
│   │   └── 📄 ...              # Other AI services
│   ├── 📁 database/            # Database Layer
│   │   ├── 📄 models.py        # SQLAlchemy models
│   │   └── 📄 database.py      # Database connection
│   ├── 📄 main.py             # FastAPI application
│   └── 📄 requirements.txt    # Python dependencies
├── 📁 uploads/                 # File uploads
├── 📁 reports/                # Generated reports
├── 📁 logs/                   # Application logs
└── 📄 README.md              # This file
```

### 🔧 Technology Details

#### Frontend Technologies
| Technology | Version | Purpose |
|------------|---------|---------|
| **Next.js** | 14.0.0 | React framework with App Router |
| **TypeScript** | 5.0.0 | Type-safe development |
| **React** | 18.2.0 | UI library |
| **Tailwind CSS** | 3.3.0 | Utility-first CSS framework |
| **Framer Motion** | 10.16.0 | Animation library |
| **React Hook Form** | 7.48.0 | Form handling |
| **React Dropzone** | 14.2.0 | File upload |
| **React Hot Toast** | 2.4.0 | Notifications |
| **Lucide React** | 0.292.0 | Icon library |
| **Recharts** | 3.1.0 | Data visualization |
| **React Webcam** | 7.2.0 | Video integration |

#### Backend Technologies
| Technology | Version | Purpose |
|------------|---------|---------|
| **FastAPI** | 0.104.1 | High-performance web framework |
| **Python** | 3.8+ | Programming language |
| **SQLAlchemy** | 2.0.23 | Database ORM |
| **Uvicorn** | 0.24.0 | ASGI server |
| **Pydantic** | Built-in | Data validation |
| **Python-multipart** | 0.0.6 | File upload handling |
| **Pymongo** | 4.6.0 | MongoDB driver |
| **Motor** | 3.3.2 | Async MongoDB driver |

#### AI & ML Technologies
| Technology | Version | Purpose |
|------------|---------|---------|
| **OpenAI GPT-4** | Latest | Natural language processing |
| **spaCy** | 3.7.2 | Advanced NLP |
| **scikit-learn** | 1.3.0 | Machine learning |
| **NumPy** | 1.24.3 | Numerical computing |
| **Pandas** | 2.0.3 | Data manipulation |
| **Computer Vision** | Custom | Behavioral analysis |

#### External Integrations
| Service | Purpose |
|---------|---------|
| **Microsoft Teams API** | Meeting creation and scheduling |
| **Gmail SMTP** | Email automation |
| **PDF Generation** | Report creation |
| **MongoDB Atlas** | Cloud database |
| **Computer Vision APIs** | Real-time analysis |

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here

# Email Configuration (Gmail)
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your-email@gmail.com
EMAIL_PASSWORD=your-app-password

# Database Configuration
DATABASE_URL=sqlite:///./ai_interview.db
# For PostgreSQL: postgresql://user:password@localhost/db

# MongoDB Atlas Configuration
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
MONGODB_DATABASE=ai_interview_system

# Application Settings
DEBUG=True
LOG_LEVEL=INFO
SECRET_KEY=your-secret-key-here

# Frontend Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Frontend Environment

Create `.env.local` in the `ai-interview-app` directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

---

## 📊 API Endpoints

### CV Analysis
- `POST /api/v1/cv-analysis/upload-job-description` - Create job descriptions
- `POST /api/v1/cv-analysis/upload-cvs` - Upload CV files
- `POST /api/v1/cv-analysis/analyze-candidates` - AI CV analysis
- `GET /api/v1/cv-analysis/job/{job_id}` - Get job details

### Interview System
- `POST /api/v1/interview/start` - Start AI interview
- `POST /api/v1/interview/process-response` - Process interview responses
- `POST /api/v1/interview/end` - End interview session
- `GET /api/v1/interview/status/{id}` - Get interview status

### Conscious Avatar System
- `POST /api/v1/conscious-avatar/initialize` - Initialize conscious avatar
- `POST /api/v1/conscious-avatar/interact` - Interact with avatar
- `GET /api/v1/conscious-avatar/status` - Get avatar status
- `POST /api/v1/conscious-avatar/learn` - Trigger learning process

### Teams Integration
- `POST /api/v1/teams/create-meeting` - Create Teams meeting
- `POST /api/v1/teams/send-invite` - Send meeting invitation

### Reports
- `POST /api/v1/reports/generate-final` - Generate final report
- `POST /api/v1/reports/send-pdf-email` - Send PDF report via email

### Dashboard
- `GET /api/v1/dashboard/stats` - Get dashboard statistics
- `GET /api/v1/dashboard/recent-interviews` - Get recent interviews
- `GET /api/v1/dashboard/analytics/chart-data` - Get analytics data

---

## 🎯 Key Features Deep Dive

### 🤖 Conscious AI Avatar System

The system features a revolutionary conscious AI avatar that:

- **Learns and Adapts**: Continuously improves through interactions
- **Emotional Intelligence**: Understands and responds to human emotions
- **Context Awareness**: Maintains conversation context and memory
- **Natural Conversations**: Human-like responses and personality
- **Behavioral Analysis**: Real-time assessment of candidate behavior

### 📄 Advanced CV Analysis

- **Multi-format Support**: PDF, DOC, DOCX, TXT files
- **Intelligent Parsing**: Extract skills, experience, education
- **Semantic Matching**: Advanced algorithms for job-candidate matching
- **Automated Scoring**: Comprehensive candidate evaluation
- **Bulk Processing**: Handle hundreds of CVs simultaneously

### 🎥 Virtual Interview Experience

- **Real-time Video/Audio**: Full multimedia integration
- **Dynamic Questioning**: Context-aware question generation
- **Behavioral Assessment**: Body language and emotion analysis
- **Performance Tracking**: Real-time scoring and feedback
- **Session Recording**: Complete interview documentation

### 📊 Comprehensive Analytics

- **Performance Metrics**: Detailed scoring and ranking
- **Trend Analysis**: Historical data and improvement tracking
- **Comparative Analysis**: Candidate ranking and comparison
- **Predictive Insights**: Success probability assessment
- **Visual Dashboards**: Interactive charts and graphs

---

## 🚀 Deployment

### 🌐 Frontend Deployment

#### Vercel Deployment (Recommended)

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend directory
cd ai-interview-app

# Build the application
npm run build

# Deploy to Vercel
vercel --prod

# Or deploy with custom settings
vercel --prod --name ai-interview-app
```

#### Netlify Deployment

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Build the application
npm run build

# Deploy to Netlify
netlify deploy --prod --dir=.next
```

#### Docker Frontend Deployment

```dockerfile
# Dockerfile.frontend
FROM node:18-alpine

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

EXPOSE 3000
CMD ["npm", "start"]
```

```bash
# Build and run frontend container
docker build -f Dockerfile.frontend -t ai-interview-frontend .
docker run -p 3000:3000 ai-interview-frontend
```

### 🐍 Backend Deployment

#### Docker Deployment (Recommended)

```dockerfile
# Dockerfile.backend
FROM python:3.9-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p uploads reports logs

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Start the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
# Build and run backend container
docker build -f Dockerfile.backend -t ai-interview-backend .
docker run -p 8000:8000 --env-file .env ai-interview-backend

# Run with Docker Compose
docker-compose up -d
```

#### Docker Compose Setup

```yaml
# docker-compose.yml
version: '3.8'

services:
  frontend:
    build:
      context: ./ai-interview-app
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000
    depends_on:
      - backend

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/ai_interview
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      - db
    volumes:
      - ./uploads:/app/uploads
      - ./reports:/app/reports
      - ./logs:/app/logs

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=ai_interview
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

#### Heroku Deployment

```bash
# Install Heroku CLI
# Download from: https://devcenter.heroku.com/articles/heroku-cli

# Login to Heroku
heroku login

# Create Heroku app
heroku create your-ai-interview-app

# Set environment variables
heroku config:set OPENAI_API_KEY=your-openai-key
heroku config:set DATABASE_URL=your-database-url
heroku config:set SECRET_KEY=your-secret-key
heroku config:set EMAIL_USERNAME=your-email
heroku config:set EMAIL_PASSWORD=your-app-password

# Add PostgreSQL addon
heroku addons:create heroku-postgresql:hobby-dev

# Deploy
git push heroku main

# Open the app
heroku open
```

#### Railway Deployment

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Initialize project
railway init

# Deploy
railway up

# Set environment variables
railway variables set OPENAI_API_KEY=your-key
railway variables set DATABASE_URL=your-database-url
```

#### DigitalOcean App Platform

```yaml
# .do/app.yaml
name: ai-interview-system
services:
  - name: backend
    source_dir: /backend
    github:
      repo: yourusername/ai-interview-system
      branch: main
    run_command: uvicorn main:app --host 0.0.0.0 --port $PORT
    environment_slug: python
    instance_count: 1
    instance_size_slug: basic-xxs
    envs:
      - key: OPENAI_API_KEY
        value: ${OPENAI_API_KEY}
      - key: DATABASE_URL
        value: ${DATABASE_URL}

  - name: frontend
    source_dir: /ai-interview-app
    github:
      repo: yourusername/ai-interview-system
      branch: main
    run_command: npm start
    environment_slug: node-js
    instance_count: 1
    instance_size_slug: basic-xxs
    envs:
      - key: NEXT_PUBLIC_API_URL
        value: ${BACKEND_URL}
```

### 🔧 Environment Configuration for Production

#### Required Environment Variables

```env
# Application Settings
DEBUG=False
LOG_LEVEL=WARNING
SECRET_KEY=your-production-secret-key-here
ENVIRONMENT=production

# Database Configuration
DATABASE_URL=postgresql://user:password@host:port/database
# or for SQLite: sqlite:///./ai_interview.db

# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here

# Email Configuration
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your-email@gmail.com
EMAIL_PASSWORD=your-app-password

# MongoDB Atlas (Optional)
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
MONGODB_DATABASE=ai_interview_system

# Frontend Configuration
NEXT_PUBLIC_API_URL=https://your-backend-domain.com
NEXT_PUBLIC_BACKEND_URL=https://your-backend-domain.com
```

#### Security Best Practices

```bash
# Generate secure secret key
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Use environment-specific configurations
# Development: .env.development
# Production: .env.production
# Testing: .env.test

# Enable HTTPS in production
# Set up SSL certificates
# Configure CORS properly
```

### 📊 Monitoring & Logging

#### Application Monitoring

```bash
# Set up logging
export LOG_LEVEL=INFO
export LOG_FILE=logs/ai_interview.log

# Monitor application health
curl -f http://localhost:8000/health

# Check application metrics
curl http://localhost:8000/metrics
```

#### Database Monitoring

```sql
-- PostgreSQL monitoring queries
SELECT COUNT(*) FROM candidates;
SELECT COUNT(*) FROM interviews;
SELECT AVG(score) FROM interview_results;

-- Check database size
SELECT pg_size_pretty(pg_database_size('ai_interview'));
```

### 🔄 CI/CD Pipeline

#### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy AI Interview System

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          python test_system.py

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Heroku
        uses: akhileshns/heroku-deploy@v3.12.12
        with:
          heroku_api_key: ${{ secrets.HEROKU_API_KEY }}
          heroku_app_name: ${{ secrets.HEROKU_APP_NAME }}
          heroku_email: ${{ secrets.HEROKU_EMAIL }}

  deploy-frontend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          vercel-args: '--prod'
```

---

## 🔒 Security Features

- **API Key Management**: Secure environment variable storage
- **Input Validation**: Comprehensive request validation
- **CORS Configuration**: Proper cross-origin settings
- **Rate Limiting**: API endpoint protection
- **Data Encryption**: Sensitive data protection
- **File Upload Security**: Secure file handling and validation

---

## 📈 Performance Optimization

- **Code Splitting**: Efficient bundle management
- **Lazy Loading**: On-demand component loading
- **API Caching**: Intelligent response caching
- **Database Optimization**: Efficient query patterns
- **CDN Integration**: Static asset optimization
- **Image Optimization**: Automatic image compression

---

## 🧪 Testing & Development

### 🔬 Backend Testing

```bash
# Run comprehensive system tests
python test_system.py

# Test specific components
python test_conscious_avatar.py
python test_cv_extraction.py
python test_mongodb_connection.py
python test_minimal.py

# Run health checks
python health_check.py

# Test API endpoints
python test_routes.py
```

### 🎨 Frontend Testing

```bash
# Navigate to frontend directory
cd ai-interview-app

# Run linting
npm run lint

# Run type checking
npx tsc --noEmit

# Run tests (if configured)
npm test

# Check for unused dependencies
npm audit
```

### 🛠️ Development Commands

#### Backend Development

```bash
# Start development server with auto-reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Start minimal server
python main_minimal.py

# Run with specific environment
python -m uvicorn main:app --reload --env-file .env

# Database operations
python recreate_db.py
python -c "from database.database import engine; from database.models import Base; Base.metadata.create_all(engine)"
```

#### Frontend Development

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Analyze bundle size
npm run analyze

# Update dependencies
npm update
npm audit fix
```

### 🔍 Debugging

#### Backend Debugging

```bash
# Enable debug mode
export DEBUG=True
export LOG_LEVEL=DEBUG

# Run with debugger
python -m pdb main.py

# Check logs
tail -f logs/ai_interview.log

# Monitor API calls
curl -v http://localhost:8000/health
```

#### Frontend Debugging

```bash
# Enable React DevTools
# Install browser extension

# Debug with console
console.log('Debug info:', data);

# Check network requests
# Open browser DevTools → Network tab

# Debug TypeScript
# Check tsconfig.json for strict mode settings
```

### 📊 Performance Monitoring

```bash
# Backend performance
python -m cProfile -o profile.stats main.py
python -c "import pstats; pstats.Stats('profile.stats').sort_stats('cumulative').print_stats(10)"

# Frontend performance
npm run build
# Check bundle analyzer output

# Database performance
python -c "from database.database import engine; print(engine.execute('SELECT COUNT(*) FROM jobs').scalar())"
```

### 🔧 Advanced Configuration

#### Custom AI Models

```python
# In backend/ai_services/config.py
CUSTOM_MODEL_CONFIG = {
    "model_name": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 2000,
    "top_p": 0.9
}
```

#### Database Optimization

```sql
-- PostgreSQL optimization
CREATE INDEX idx_candidates_skills ON candidates USING GIN(skills);
CREATE INDEX idx_interviews_date ON interviews(created_at);
ANALYZE candidates;
ANALYZE interviews;
```

#### Frontend Optimization

```javascript
// Next.js optimization
// next.config.js
module.exports = {
  experimental: {
    optimizeCss: true,
    optimizeImages: true
  },
  images: {
    domains: ['localhost'],
    formats: ['image/webp', 'image/avif']
  }
}
```

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and add tests if applicable
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to the branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### Development Guidelines

- Follow TypeScript best practices
- Use meaningful commit messages
- Add comprehensive documentation
- Include tests for new features
- Follow the existing code style

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🆘 Support & Troubleshooting

### Common Issues

1. **OpenAI API Errors**
   - Verify API key in `.env`
   - Check API quota and billing
   - Ensure proper API key format

2. **Email Sending Issues**
   - Use Gmail App Password (not regular password)
   - Enable 2-factor authentication
   - Check SMTP settings

3. **Database Errors**
   - Ensure database file permissions
   - Check database URL format
   - Run database migrations if needed

4. **Frontend Connection Issues**
   - Verify backend server is running
   - Check CORS configuration
   - Ensure correct API endpoints

### Getting Help

- **Documentation**: Check `/docs` for API documentation
- **Issues**: Report bugs and feature requests on GitHub
- **Discussions**: Join our community discussions
- **Email**: Contact us at support@ai-interview-system.com

---

## 🔮 Roadmap

### Upcoming Features

- [ ] **Multi-language Support** - International interview capabilities
- [ ] **Mobile Application** - React Native mobile app
- [ ] **Advanced Analytics** - Machine learning insights
- [ ] **Video Recording** - Interview session recording
- [ ] **ATS Integration** - Applicant Tracking System integration
- [ ] **Advanced AI Models** - Custom model training
- [ ] **WebSocket Integration** - Real-time updates
- [ ] **Advanced Reporting** - Custom report templates

### Future Enhancements

- [ ] **Voice Recognition** - Advanced speech-to-text capabilities
- [ ] **Sentiment Analysis** - Enhanced emotional intelligence
- [ ] **Predictive Analytics** - Success probability assessment
- [ ] **Integration APIs** - Third-party platform integration
- [ ] **Advanced Security** - Enhanced data protection

---

## 🙏 Acknowledgments

- **OpenAI** for providing the GPT-4 API
- **Microsoft** for Teams integration capabilities
- **FastAPI** community for the excellent web framework
- **Next.js** team for the amazing React framework
- **Tailwind CSS** for the utility-first CSS framework

---

<div align="center">

**Made with ❤️ by Muhammad Hanan**

[![GitHub stars](https://img.shields.io/github/stars/yourusername/ai-interview-system?style=social)](https://github.com/yourusername/ai-interview-system/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/ai-interview-system?style=social)](https://github.com/yourusername/ai-interview-system/network)
[![GitHub issues](https://img.shields.io/github/issues/yourusername/ai-interview-system)](https://github.com/yourusername/ai-interview-system/issues)
[![GitHub license](https://img.shields.io/github/license/yourusername/ai-interview-system)](https://github.com/yourusername/ai-interview-system/blob/main/LICENSE)

**⭐ Star this repository if you find it helpful!**

</div>
