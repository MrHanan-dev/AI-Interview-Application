@echo off
echo 🚀 Setting up AI Interview Application...

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js 18+ first.
    pause
    exit /b 1
)

REM Check if npm is installed
npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ npm is not installed. Please install npm first.
    pause
    exit /b 1
)

echo ✅ Node.js and npm are installed

REM Install dependencies
echo 📦 Installing dependencies...
npm install

REM Create environment file
echo 🔧 Creating environment file...
if not exist .env.local (
    echo BACKEND_URL=http://localhost:8000 > .env.local
    echo ✅ Environment file created
) else (
    echo ✅ Environment file already exists
)

REM Build the application
echo 🔨 Building the application...
npm run build

echo ✅ Setup complete!
echo.
echo 🎉 AI Interview Application is ready!
echo.
echo To start the development server:
echo   npm run dev
echo.
echo To deploy to Vercel:
echo   1. Push to GitHub
echo   2. Connect to Vercel
echo   3. Deploy automatically
echo.
echo 📖 For more information, see README.md
pause 