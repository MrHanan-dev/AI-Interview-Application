# 🚀 AI Interview System - Installation Guide

## 📋 Prerequisites

- **Python 3.8 or higher**
- **pip** (Python package installer)
- **Git** (optional, for cloning)

## 🛠️ Quick Installation

### Method 1: Automated Setup (Recommended)

```bash
# Run the setup script
python setup.py
```

This will:
- ✅ Check Python version
- ✅ Create necessary directories
- ✅ Create .env file with your MongoDB Atlas connection
- ✅ Install all dependencies
- ✅ Set up the environment

### Method 2: Manual Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create directories
mkdir uploads reports models static templates logs

# 3. Create .env file (or copy from setup.py output)
```

## 🔧 Environment Configuration

### 1. MongoDB Atlas (Already Configured)
Your MongoDB Atlas connection is already configured:
```
MONGODB_URI=mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
MONGODB_DATABASE=ai_interview_system
```

### 2. OpenAI API Key (Optional)
For AI features, add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Email Configuration (Optional)
For email features, add your Gmail credentials:
```
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

## 🚀 Running the Application

### 1. Start the Server
```bash
python run.py
```

### 2. Access the Application
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **MongoDB API**: http://localhost:8000/api/v1/mongodb

### 3. Test MongoDB Connection
```bash
python test_mongodb_connection.py
```

### 4. Test Conscious Avatar
```bash
python test_conscious_avatar.py
```

## 🗄️ MongoDB Atlas Features

Your MongoDB Atlas is configured with these collections:
- **jobs** - Job postings and requirements
- **candidates** - Candidate profiles
- **interviews** - Interview sessions
- **interview_responses** - Candidate responses
- **analytics** - Behavioral analytics
- **conscious_avatar** - AI consciousness states
- **knowledge_base** - AI knowledge chunks
- **learning_history** - Learning experiences

## 🔍 Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'uvicorn'**
   ```bash
   pip install -r requirements.txt
   ```

2. **MongoDB Connection Failed**
   - Check your internet connection
   - Verify MongoDB Atlas cluster is running
   - Check firewall settings

3. **Port Already in Use**
   ```bash
   # Change port in run.py or kill existing process
   netstat -ano | findstr :8000
   taskkill /PID <PID> /F
   ```

4. **Permission Errors**
   ```bash
   # Run as administrator or use virtual environment
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

### Dependencies Installation Issues

If you encounter issues with specific packages:

```bash
# Install core dependencies first
pip install fastapi uvicorn pymongo python-dotenv

# Then install the rest
pip install -r requirements.txt
```

### Windows-Specific Issues

1. **Microsoft Visual C++ Build Tools**
   ```bash
   # Install Visual Studio Build Tools
   # Or use pre-compiled wheels
   pip install --only-binary=all -r requirements.txt
   ```

2. **Path Issues**
   ```bash
   # Use full paths
   python -m pip install -r requirements.txt
   ```

## 📊 Verification

After installation, verify everything works:

1. **Check Server Health**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Test MongoDB Connection**
   ```bash
   python test_mongodb_connection.py
   ```

3. **Check API Documentation**
   - Open http://localhost:8000/docs in your browser

## 🎯 Next Steps

1. **Configure API Keys** (Optional)
   - Add OpenAI API key for AI features
   - Add email credentials for notifications

2. **Test Features**
   - Test MongoDB Atlas connection
   - Test conscious avatar system
   - Test interview system

3. **Customize Settings**
   - Edit `.env` file for custom configuration
   - Modify settings in `backend/ai_services/config.py`

## 📞 Support

If you encounter issues:

1. **Check the logs** in the terminal output
2. **Verify MongoDB Atlas** connection
3. **Check Python version** (3.8+ required)
4. **Ensure all dependencies** are installed

## 🎉 Success!

Once everything is running, you'll have:
- ✅ MongoDB Atlas connected and working
- ✅ Conscious Avatar system with human-like brain
- ✅ Complete AI Interview System
- ✅ All APIs functional and documented

Your AI Interview System is now ready to use! 🚀 