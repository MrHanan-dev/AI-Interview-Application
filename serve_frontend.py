#!/usr/bin/env python3
"""
Simple HTTP Server for AI Interview System Frontend
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

def main():
    # Change to the project directory
    os.chdir(Path(__file__).parent)
    
    # Create frontend directory if it doesn't exist
    Path("frontend").mkdir(exist_ok=True)
    
    # Set up the server
    PORT = 3000
    
    # Change to frontend directory
    os.chdir("frontend")
    
    # Create a simple HTTP server
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🌐 Frontend server running on http://localhost:{PORT}")
        print(f"📁 Serving files from: {os.getcwd()}")
        print(f"🔗 Open your browser to: http://localhost:{PORT}")
        print("\n💡 Make sure your backend server is running on http://localhost:8000")
        print("   Run: python start_server.py")
        
        # Open browser automatically
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except:
            print("Could not open browser automatically. Please open manually.")
        
        print("\n🛑 Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Shutting down frontend server...")
            httpd.shutdown()

if __name__ == "__main__":
    main() 