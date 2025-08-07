# AI Interview Application

A comprehensive AI-powered interview platform that automates the entire hiring process from CV analysis to final candidate selection.

## 🚀 Features

### Core Workflow
1. **Job Description Creation** - Define detailed job requirements and responsibilities
2. **CV Upload & Analysis** - Upload 500+ CVs and AI-powered screening
3. **AI Screening** - Automatically shortlist top 100 candidates
4. **Teams Integration** - Generate automated interview invites
5. **Virtual Interviews** - Conduct AI-powered interviews with human-like avatars
6. **Final Selection** - Select top 3 candidates with detailed reasoning
7. **PDF Reports** - Generate comprehensive selection reports

### Technical Features
- **Real Backend Integration** - Connected to FastAPI backend with CV analysis and AI avatar systems
- **AI-Powered CV Analysis** - Advanced CV parsing and candidate scoring
- **Human-like AI Avatars** - Realistic interview experience with emotional intelligence
- **Teams API Integration** - Automated interview scheduling
- **PDF Report Generation** - Professional selection reports with reasoning
- **Responsive Design** - Modern UI with Tailwind CSS and Framer Motion

## 🛠 Technology Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Smooth animations and transitions
- **React Hook Form** - Form handling and validation
- **React Dropzone** - File upload functionality
- **React Hot Toast** - User notifications
- **Lucide React** - Modern icon library

### Backend Integration
- **FastAPI** - High-performance Python web framework
- **CV Analysis API** - AI-powered CV parsing and scoring
- **Interview System API** - AI avatar management and interview processing
- **PostgreSQL** - Reliable database for job and candidate data
- **AI Avatar System** - Human-like interview avatars with emotional intelligence

## 📦 Installation

### Prerequisites
- Node.js 18+ and npm
- Python 3.8+ (for backend)
- PostgreSQL (optional, SQLite used by default)

### Frontend Setup
```bash
# Navigate to the frontend directory
cd ai-interview-app

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local

# Start development server
npm run dev
```

### Backend Setup
```bash
# Navigate to the backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Start the backend server
python main_minimal.py
```

## 🔧 Configuration

### Environment Variables
Create `.env.local` in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend Configuration
The backend uses SQLite by default. For production, configure PostgreSQL in `backend/database/database.py`.

## 🚀 Usage

### 1. Create Job Description
- Fill in job title, company, and requirements
- Add required skills, responsibilities, and benefits
- Submit to create job record in backend

### 2. Upload CVs
- Drag and drop 500+ CV files (PDF, DOC, DOCX, TXT)
- Real-time upload progress tracking
- Backend CV analysis and candidate extraction

### 3. AI Screening
- Automatic analysis of uploaded CVs
- AI-powered candidate scoring and ranking
- Shortlist top 100 candidates based on job requirements

### 4. Schedule Interviews
- Generate Teams meeting links for shortlisted candidates
- Automated email invitations
- Interview scheduling management

### 5. Conduct Virtual Interviews
- AI-powered interview avatars with human-like responses
- Real-time conversation processing
- Emotional intelligence and context awareness
- Video and audio integration

### 6. Select Top Candidates
- Review interview results and scores
- Select top 3 candidates with detailed reasoning
- Consider technical skills, communication, and cultural fit

### 7. Generate Reports
- Create comprehensive PDF reports
- Include selection reasoning and candidate details
- Professional formatting for stakeholders

## 🔌 API Integration

### Backend APIs
- `POST /api/v1/cv-analysis/upload-job-description` - Create job descriptions
- `POST /api/v1/cv-analysis/upload-cvs` - Upload CV files
- `POST /api/v1/cv-analysis/analyze-candidates` - AI CV analysis
- `POST /api/v1/interview/start` - Start AI interview
- `POST /api/v1/interview/process-response` - Process interview responses
- `POST /api/v1/interview/end` - End interview session

### Frontend API Service
The application includes a comprehensive API service (`lib/api.ts`) that handles all backend communication with proper error handling and type safety.

## 🎯 Key Features

### AI-Powered CV Analysis
- Advanced CV parsing and text extraction
- Skills matching and experience evaluation
- Automated candidate scoring and ranking
- Support for multiple file formats

### Human-like AI Avatars
- Emotional intelligence and context awareness
- Natural conversation flow
- Realistic interview questions and responses
- Voice tone and facial expression simulation

### Teams Integration
- Automated meeting link generation
- Email invitation system
- Interview scheduling management
- Calendar integration

### Professional Reporting
- Comprehensive PDF report generation
- Selection reasoning and candidate details
- Professional formatting and branding
- Stakeholder-ready documentation

## 🚀 Deployment

### Vercel Deployment
```bash
# Build the application
npm run build

# Deploy to Vercel
vercel --prod
```

### Environment Configuration
Set the following environment variables in Vercel:
- `NEXT_PUBLIC_API_URL` - Backend API URL
- `DATABASE_URL` - Database connection string
- `OPENAI_API_KEY` - OpenAI API key for AI features

## 🔒 Security

- CORS configuration for secure API communication
- Input validation and sanitization
- Secure file upload handling
- Environment variable protection

## 📊 Performance

- Optimized bundle size with Next.js
- Lazy loading and code splitting
- Efficient API caching
- Responsive design for all devices

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Check the documentation
- Review the API documentation
- Open an issue on GitHub

## 🔮 Future Enhancements

- Advanced AI avatar customization
- Multi-language interview support
- Integration with more HR platforms
- Advanced analytics and reporting
- Mobile application development 