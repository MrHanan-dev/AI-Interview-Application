# AI Interview System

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
