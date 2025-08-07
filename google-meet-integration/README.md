# Google Meet Integration for AI Interview System

This Node.js Express app creates **real Google Meet meetings** for your AI Interview system using Google OAuth 2.0 and Google Calendar API.

## 🚀 Features

- ✅ **Real Google OAuth 2.0 Authentication**
- ✅ **Creates actual Google Meet meetings**
- ✅ **Google Calendar integration**
- ✅ **Automatic browser opening**
- ✅ **Clean web interface**
- ✅ **Real meeting links that work immediately**

## 📋 Setup Instructions

### 1. Install Dependencies
```bash
npm install
```

### 2. Configure Google OAuth
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Calendar API
4. Create OAuth 2.0 credentials
5. Add `http://localhost:3000/oauth2callback` to authorized redirect URIs

### 3. Configure Environment Variables
Create a `.env` file:
```env
CLIENT_ID=your_google_client_id_here
CLIENT_SECRET=your_google_client_secret_here
REDIRECT_URI=http://localhost:3000/oauth2callback
PORT=3000
```

### 4. Run the Application
```bash
npm start
```

## 🎯 Usage

1. **Start the server** - Browser opens automatically
2. **Click "Authenticate with Google"** - Complete OAuth flow
3. **Fill in meeting details** - Candidate name, job title, date, time
4. **Click "Create Google Meet"** - Real meeting is created
5. **Copy the meeting link** - Share with candidates

## 🔗 Integration with AI Interview System

Replace the fake meeting generation in your Python backend with calls to this Node.js service:

```python
# In your Python backend
import requests

def create_real_google_meet(candidate_name, job_title, interview_date, interview_time, duration=30):
    """Create real Google Meet using Node.js service"""
    try:
        response = requests.post('http://localhost:3000/create-meeting', json={
            'candidateName': candidate_name,
            'jobTitle': job_title,
            'interviewDate': interview_date,
            'interviewTime': interview_time,
            'duration': duration
        })
        
        if response.status_code == 200:
            return response.json()['meetLink']
        else:
            raise Exception('Failed to create meeting')
            
    except Exception as e:
        logger.error(f"Error creating Google Meet: {e}")
        return None
```

## 🎉 Benefits

- **Real meetings** that candidates can join immediately
- **Professional Google Meet experience**
- **Calendar integration** with reminders
- **No more "Invalid meeting ID" errors**
- **Scalable and reliable**

## 🔧 API Endpoints

- `GET /` - Main interface
- `GET /auth` - Start OAuth flow
- `GET /oauth2callback` - OAuth callback
- `POST /create-meeting` - Create Google Meet
- `GET /health` - Health check

## 🚨 Important Notes

- Keep your OAuth credentials secure
- The service must be running for your AI Interview system to create real meetings
- Google Meet links are valid and can be joined immediately
- All meetings are created in your primary Google Calendar 