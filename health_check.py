#!/usr/bin/env python3
"""
Quick Health Check for AI Interview System
"""

import requests
import sys

def check_health():
    """Check if the server is running and healthy"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("Server is healthy!")
            print(f"Status: {data.get('status', 'unknown')}")
            print(f"Services: {', '.join(data.get('services', []))}")
            return True
        else:
            print(f"Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("Cannot connect to server. Is it running?")
        return False
    except Exception as e:
        print(f"Error checking health: {e}")
        return False

if __name__ == "__main__":
    success = check_health()
    sys.exit(0 if success else 1)
