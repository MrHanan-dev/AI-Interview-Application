# Start AI Interview Application
Write-Host "🚀 Starting AI Interview Application..." -ForegroundColor Green

# Kill any existing processes
Write-Host "🔄 Stopping existing processes..." -ForegroundColor Yellow
taskkill /f /im python.exe 2>$null
taskkill /f /im node.exe 2>$null

# Start Backend
Write-Host "🔧 Starting Backend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\Users\muham\Downloads\AI Interview\backend'; python main_minimal.py" -WindowStyle Normal

# Wait a moment
Start-Sleep -Seconds 3

# Start Frontend
Write-Host "🎨 Starting Frontend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\Users\muham\Downloads\AI Interview\ai-interview-app'; npm run dev" -WindowStyle Normal

Write-Host "✅ Both servers should now be starting!" -ForegroundColor Green
Write-Host "🌐 Frontend: http://localhost:3000" -ForegroundColor White
Write-Host "🔧 Backend: http://localhost:8000" -ForegroundColor White
Write-Host "📊 Health Check: http://localhost:8000/health" -ForegroundColor White 