@echo off
echo Starting AI Interview Application...

echo Starting Backend Server...
start "Backend Server" cmd /k "cd backend && python main_minimal.py"

timeout /t 5

echo Starting Frontend Server...
start "Frontend Server" cmd /k "cd ai-interview-app && npm run dev"

echo Both servers are starting...
echo Frontend: http://localhost:3000
echo Backend: http://localhost:8000
echo Health Check: http://localhost:8000/health

pause 