# Enhanced AI Interview System Setup Guide

This guide covers the complete setup of the enhanced AI Interview System with:
- **Next.js Frontend Dashboard**
- **Advanced AI Avatar with Real Human-like Features**
- **Custom LLM Training System**
- **MongoDB Atlas Database**

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Backend Setup](#backend-setup)
3. [Frontend Setup](#frontend-setup)
4. [Database Setup](#database-setup)
5. [AI Model Setup](#ai-model-setup)
6. [Advanced Avatar Setup](#advanced-avatar-setup)
7. [Custom LLM Training](#custom-llm-training)
8. [Environment Configuration](#environment-configuration)
9. [Running the System](#running-the-system)
10. [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements
- **Python 3.9+**
- **Node.js 18+**
- **Git**
- **Docker** (optional)
- **GPU** (recommended for AI models)

### Required Accounts
- **MongoDB Atlas** account
- **OpenAI API** key (optional, for fallback)
- **Wandb** account (optional, for experiment tracking)

## Backend Setup

### 1. Clone and Setup Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration

Create `.env` file in the backend directory:

```env
# Database Configuration
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/ai_interview_system
MONGODB_DATABASE=ai_interview_system

# AI Configuration
OPENAI_API_KEY=your_openai_api_key
USE_LOCAL_LLM=true
LOCAL_MODEL_NAME=microsoft/DialoGPT-medium

# Avatar Configuration
AVATAR_VOICE_ENABLED=true
AVATAR_VISUAL_ENABLED=true
AVATAR_EMOTION_ENABLED=true

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# Application Settings
SECRET_KEY=your_secret_key_here
DEBUG=true
HOST=0.0.0.0
PORT=8000

# File Upload Settings
UPLOAD_DIR=uploads
MAX_FILE_SIZE=10485760  # 10MB

# Computer Vision Settings
CV_CONFIDENCE_THRESHOLD=0.7
CV_FRAME_RATE=30

# Interview Settings
INTERVIEW_DURATION=1800  # 30 minutes
INTERVIEW_QUESTIONS_PER_PHASE=3

# Security
JWT_SECRET_KEY=your_jwt_secret
CORS_ORIGINS=["http://localhost:3000"]

# Optional: Wandb for experiment tracking
WANDB_API_KEY=your_wandb_api_key
USE_WANDB=false
```

## Frontend Setup

### 1. Setup Next.js Frontend

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local
```

### 2. Frontend Environment Configuration

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=AI Interview System
NEXT_PUBLIC_ENABLE_ANALYTICS=true
```

### 3. Start Frontend Development Server

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Database Setup

### 1. MongoDB Atlas Setup

1. **Create MongoDB Atlas Account**
   - Go to [MongoDB Atlas](https://www.mongodb.com/atlas)
   - Sign up for a free account

2. **Create Cluster**
   - Click "Build a Database"
   - Choose "FREE" tier
   - Select cloud provider and region
   - Click "Create"

3. **Configure Network Access**
   - Go to "Network Access"
   - Click "Add IP Address"
   - Add `0.0.0.0/0` for development (restrict for production)

4. **Create Database User**
   - Go to "Database Access"
   - Click "Add New Database User"
   - Create username and password
   - Select "Read and write to any database"

5. **Get Connection String**
   - Go to "Database"
   - Click "Connect"
   - Choose "Connect your application"
   - Copy the connection string

6. **Update Environment Variables**
   ```env
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/ai_interview_system
   ```

### 2. Initialize Database

```bash
# Run database initialization
python -c "from backend.database.mongodb_database import MongoDBConfig; config = MongoDBConfig(); config.connect(); print('Database connected successfully')"
```

## AI Model Setup

### 1. Custom LLM Training Setup

```bash
# Navigate to backend
cd backend

# Create model directories
mkdir -p models/custom_llm
mkdir -p data/training
mkdir -p data/evaluation
```

### 2. Initialize Custom LLM

```python
# Run in Python console
from backend.ai_services.custom_llm_trainer import CustomLLMTrainer

# Initialize trainer
trainer = CustomLLMTrainer({
    'model_path': 'models/custom_llm',
    'base_model': 'microsoft/DialoGPT-medium',
    'use_wandb': False
})

# Initialize model
trainer.initialize_model()
print("Custom LLM initialized successfully")
```

### 3. Prepare Training Data

Create sample training data:

```python
# Sample training data
training_data = [
    {
        'conversation': [
            {'speaker': 'interviewer', 'text': 'Tell me about yourself.'},
            {'speaker': 'candidate', 'text': 'I am a software engineer with 5 years of experience.'},
            {'speaker': 'interviewer', 'text': 'What are your technical skills?'},
            {'speaker': 'candidate', 'text': 'I specialize in Python, JavaScript, and cloud technologies.'}
        ],
        'job_info': {'title': 'Software Engineer', 'company': 'Tech Corp'},
        'candidate_info': {'name': 'John Doe'},
        'evaluation': {'score': 85, 'confidence': 0.8, 'feedback': 'Good technical background'}
    }
]

# Prepare training data
training_texts = trainer.prepare_training_data(training_data)
print(f"Prepared {len(training_texts)} training samples")
```

## Advanced Avatar Setup

### 1. Voice System Setup

```bash
# Install additional audio dependencies
pip install librosa soundfile gtts pygame

# Test voice synthesis
python -c "
from backend.ai_services.advanced_avatar import AdvancedAvatar
avatar = AdvancedAvatar()
print('Avatar voice system ready')
"
```

### 2. Visual System Setup

```bash
# Install computer vision dependencies
pip install opencv-python mediapipe pillow

# Test visual system
python -c "
import cv2
import mediapipe as mp
print('Visual system dependencies installed')
"
```

### 3. Initialize Advanced Avatar

```python
# Initialize advanced avatar
from backend.ai_services.advanced_avatar import AdvancedAvatar

avatar_config = {
    'use_local_llm': True,
    'voice_enabled': True,
    'visual_enabled': True,
    'emotion_enabled': True
}

avatar = AdvancedAvatar(avatar_config)
print("Advanced avatar initialized successfully")
```

## Custom LLM Training

### 1. Basic Training

```python
# Train the model
from backend.ai_services.custom_llm_trainer import CustomLLMTrainer

trainer = CustomLLMTrainer()
trainer.initialize_model()

# Create training datasets
train_dataset, val_dataset = trainer.create_training_dataset(training_texts)

# Train model
training_args = {
    'num_train_epochs': 3,
    'per_device_train_batch_size': 2,
    'learning_rate': 5e-5,
    'warmup_steps': 100
}

training_result = trainer.train_model(train_dataset, val_dataset, training_args)
print("Training completed!")
```

### 2. Model Evaluation

```python
# Evaluate the trained model
test_data = [
    {
        'prompt': '[INTERVIEWER] Tell me about your experience with Python.',
        'expected_response': 'I have 3 years of experience with Python, including web development and data analysis.'
    }
]

evaluation_results = trainer.evaluate_model(test_data)
print(f"Model evaluation: {evaluation_results}")
```

### 3. Generate Interview Questions

```python
# Generate interview questions using trained model
job_info = {'title': 'Senior Software Engineer', 'company': 'Tech Corp'}
candidate_info = {'name': 'Jane Smith'}

question = trainer.generate_interview_question(job_info, candidate_info, 'technical')
print(f"Generated question: {question}")
```

## Environment Configuration

### 1. Complete Environment File

Create a comprehensive `.env` file:

```env
# ===== DATABASE CONFIGURATION =====
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/ai_interview_system
MONGODB_DATABASE=ai_interview_system

# ===== AI CONFIGURATION =====
OPENAI_API_KEY=your_openai_api_key
USE_LOCAL_LLM=true
LOCAL_MODEL_NAME=microsoft/DialoGPT-medium
MODEL_PATH=models/custom_llm

# ===== AVATAR CONFIGURATION =====
AVATAR_VOICE_ENABLED=true
AVATAR_VISUAL_ENABLED=true
AVATAR_EMOTION_ENABLED=true
AVATAR_RESPONSE_DELAY=0.8

# ===== EMAIL CONFIGURATION =====
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
EMAIL_FROM=noreply@aiinterview.com

# ===== APPLICATION SETTINGS =====
SECRET_KEY=your_secret_key_here
DEBUG=true
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=["http://localhost:3000"]

# ===== FILE UPLOAD SETTINGS =====
UPLOAD_DIR=uploads
MAX_FILE_SIZE=10485760
ALLOWED_EXTENSIONS=pdf,doc,docx,txt

# ===== COMPUTER VISION SETTINGS =====
CV_CONFIDENCE_THRESHOLD=0.7
CV_FRAME_RATE=30
CV_FACE_DETECTION_MODEL=1
CV_MIN_DETECTION_CONFIDENCE=0.5

# ===== INTERVIEW SETTINGS =====
INTERVIEW_DURATION=1800
INTERVIEW_QUESTIONS_PER_PHASE=3
INTERVIEW_PHASES=introduction,technical_assessment,behavioral_assessment,closing

# ===== SECURITY SETTINGS =====
JWT_SECRET_KEY=your_jwt_secret_key
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# ===== OPTIONAL: EXPERIMENT TRACKING =====
WANDB_API_KEY=your_wandb_api_key
USE_WANDB=false
WANDB_PROJECT=ai-interview-system

# ===== REDIS (OPTIONAL) =====
REDIS_URL=redis://localhost:6379
REDIS_PASSWORD=

# ===== AWS S3 (OPTIONAL) =====
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_REGION=us-east-1
S3_BUCKET=ai-interview-files
```

## Running the System

### 1. Start Backend

```bash
# Navigate to backend
cd backend

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Start the server
python run.py
```

Backend will be available at `http://localhost:8000`

### 2. Start Frontend

```bash
# Navigate to frontend
cd frontend

# Start development server
npm run dev
```

Frontend will be available at `http://localhost:3000`

### 3. Verify System

1. **Check Backend Health**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Check Frontend**
   - Open `http://localhost:3000`
   - Verify dashboard loads correctly

3. **Test API Endpoints**
   ```bash
   curl http://localhost:8000/api/dashboard/stats
   ```

## Troubleshooting

### Common Issues

#### 1. MongoDB Connection Issues
```bash
# Check MongoDB connection
python -c "
from backend.database.mongodb_database import MongoDBConfig
try:
    config = MongoDBConfig()
    config.connect()
    print('MongoDB connected successfully')
except Exception as e:
    print(f'MongoDB connection failed: {e}')
"
```

#### 2. AI Model Loading Issues
```bash
# Check model dependencies
python -c "
try:
    import torch
    import transformers
    print('AI dependencies installed correctly')
except ImportError as e:
    print(f'Missing dependency: {e}')
"
```

#### 3. Frontend Build Issues
```bash
# Clear Next.js cache
cd frontend
rm -rf .next
npm run dev
```

#### 4. Audio/Video Issues
```bash
# Check audio dependencies
python -c "
try:
    import pygame
    import librosa
    print('Audio dependencies ready')
except ImportError as e:
    print(f'Audio dependency issue: {e}')
"
```

### Performance Optimization

#### 1. GPU Acceleration
```bash
# Install CUDA version of PyTorch (if GPU available)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### 2. Model Optimization
```python
# Use smaller models for faster inference
avatar_config = {
    'use_local_llm': True,
    'local_model_name': 'microsoft/DialoGPT-small',  # Smaller model
    'voice_enabled': True,
    'visual_enabled': True
}
```

#### 3. Database Optimization
```python
# Create additional indexes for better performance
db.jobs.create_index([("title", 1), ("company", 1)])
db.candidates.create_index([("email", 1), ("status", 1)])
db.interviews.create_index([("job_id", 1), ("status", 1), ("start_time", -1)])
```

### Security Considerations

1. **Environment Variables**
   - Never commit `.env` files to version control
   - Use strong, unique passwords for all services

2. **Database Security**
   - Use MongoDB Atlas IP whitelist for production
   - Enable MongoDB Atlas security features

3. **API Security**
   - Implement proper authentication
   - Use HTTPS in production
   - Rate limit API endpoints

4. **File Upload Security**
   - Validate file types and sizes
   - Scan uploaded files for malware
   - Store files securely

## Production Deployment

### 1. Docker Setup

Create `Dockerfile` for backend:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 2. Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - MONGODB_URI=${MONGODB_URI}
    volumes:
      - ./uploads:/app/uploads
      - ./models:/app/models

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=${NEXT_PUBLIC_API_URL}
    depends_on:
      - backend
```

### 3. Deployment Commands

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or deploy to cloud platform
# (Instructions vary by platform)
```

## Support and Maintenance

### 1. Regular Maintenance

- **Database Backups**: Set up automated MongoDB Atlas backups
- **Model Updates**: Regularly retrain models with new data
- **Security Updates**: Keep dependencies updated
- **Performance Monitoring**: Monitor system performance

### 2. Monitoring

- **Application Logs**: Monitor FastAPI and Next.js logs
- **Database Performance**: Monitor MongoDB Atlas metrics
- **AI Model Performance**: Track model accuracy and response times
- **User Analytics**: Monitor dashboard usage

### 3. Scaling

- **Horizontal Scaling**: Add more backend instances
- **Database Scaling**: Upgrade MongoDB Atlas cluster
- **CDN**: Use CDN for static assets
- **Load Balancing**: Implement load balancer for multiple instances

This enhanced setup provides a complete, production-ready AI Interview System with advanced features and scalability. 