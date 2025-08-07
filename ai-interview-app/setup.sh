#!/bin/bash

echo "🚀 Setting up AI Interview Application..."

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed. Please install npm first."
    exit 1
fi

echo "✅ Node.js and npm are installed"

# Install dependencies
echo "📦 Installing dependencies..."
npm install

# Create environment file
echo "🔧 Creating environment file..."
if [ ! -f .env.local ]; then
    cp .env.example .env.local 2>/dev/null || echo "BACKEND_URL=http://localhost:8000" > .env.local
    echo "✅ Environment file created"
else
    echo "✅ Environment file already exists"
fi

# Build the application
echo "🔨 Building the application..."
npm run build

echo "✅ Setup complete!"
echo ""
echo "🎉 AI Interview Application is ready!"
echo ""
echo "To start the development server:"
echo "  npm run dev"
echo ""
echo "To deploy to Vercel:"
echo "  1. Push to GitHub"
echo "  2. Connect to Vercel"
echo "  3. Deploy automatically"
echo ""
echo "📖 For more information, see README.md" 