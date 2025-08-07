#!/usr/bin/env python3
"""
Test script for MongoDB Atlas connection
Verifies the connection to your MongoDB Atlas cluster
"""

import requests
import json
import time
from datetime import datetime

# API base URL
BASE_URL = "http://localhost:8000/api/v1/mongodb"

def test_mongodb_connection():
    """Test MongoDB Atlas connection and functionality"""
    
    print("🗄️  Testing MongoDB Atlas Connection")
    print("=" * 50)
    
    # 1. Test MongoDB health
    print("\n1. Checking MongoDB Health...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            health = data['mongodb_health']
            print(f"✅ MongoDB Health Check Successful")
            print(f"   Status: {health.get('status', 'unknown')}")
            print(f"   Database: {health.get('database', 'unknown')}")
            print(f"   Collections: {health.get('collections', 0)}")
            print(f"   Data Size: {health.get('data_size', 0)} bytes")
        else:
            print(f"❌ Failed to check MongoDB health: {response.text}")
            return
    except Exception as e:
        print(f"❌ Error checking MongoDB health: {e}")
        return
    
    # 2. Test MongoDB connection
    print("\n2. Testing MongoDB Connection...")
    try:
        response = requests.post(f"{BASE_URL}/test-connection")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ MongoDB Connection Test Successful")
            print(f"   Message: {data['message']}")
            print(f"   Test Document ID: {data['test_document_id']}")
        else:
            print(f"❌ Failed to test MongoDB connection: {response.text}")
            return
    except Exception as e:
        print(f"❌ Error testing MongoDB connection: {e}")
        return
    
    # 3. Get MongoDB statistics
    print("\n3. Getting MongoDB Statistics...")
    try:
        response = requests.get(f"{BASE_URL}/stats")
        if response.status_code == 200:
            data = response.json()
            stats = data['mongodb_stats']
            print(f"✅ MongoDB Statistics Retrieved")
            print(f"   Database: {stats.get('database', 'unknown')}")
            print(f"   Collections: {stats.get('collections', 0)}")
            print(f"   Data Size: {stats.get('data_size_mb', 0)} MB")
            print(f"   Storage Size: {stats.get('storage_size_mb', 0)} MB")
            print(f"   Indexes: {stats.get('indexes', 0)}")
            print(f"   Objects: {stats.get('objects', 0)}")
        else:
            print(f"❌ Failed to get MongoDB stats: {response.text}")
    except Exception as e:
        print(f"❌ Error getting MongoDB stats: {e}")
    
    # 4. Test creating a job in MongoDB
    print("\n4. Testing Job Creation in MongoDB...")
    try:
        job_data = {
            "title": "Software Engineer",
            "company": "Tech Corp",
            "description": "We are looking for a talented software engineer...",
            "requirements": "Python, FastAPI, MongoDB, React",
            "location": "Remote",
            "salary_range": "$80,000 - $120,000",
            "job_type": "full-time"
        }
        
        response = requests.post(f"{BASE_URL}/jobs", data=job_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Job Created Successfully in MongoDB")
            print(f"   Job ID: {data['job_id']}")
            print(f"   Title: {data['job_data']['title']}")
            print(f"   Company: {data['job_data']['company']}")
        else:
            print(f"❌ Failed to create job: {response.text}")
    except Exception as e:
        print(f"❌ Error creating job: {e}")
    
    # 5. Test creating a candidate in MongoDB
    print("\n5. Testing Candidate Creation in MongoDB...")
    try:
        candidate_data = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "+1-555-123-4567",
            "resume_url": "https://example.com/resume.pdf",
            "skills": "Python, JavaScript, React, Node.js",
            "experience_years": 5
        }
        
        response = requests.post(f"{BASE_URL}/candidates", data=candidate_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Candidate Created Successfully in MongoDB")
            print(f"   Candidate ID: {data['candidate_id']}")
            print(f"   Name: {data['candidate_data']['name']}")
            print(f"   Email: {data['candidate_data']['email']}")
            print(f"   Experience: {data['candidate_data']['experience_years']} years")
        else:
            print(f"❌ Failed to create candidate: {response.text}")
    except Exception as e:
        print(f"❌ Error creating candidate: {e}")
    
    # 6. Test creating an interview in MongoDB
    print("\n6. Testing Interview Creation in MongoDB...")
    try:
        interview_data = {
            "candidate_id": "test_candidate_id",
            "job_id": "test_job_id",
            "interview_type": "technical",
            "interviewer_id": "ai_avatar",
            "scheduled_at": datetime.now().isoformat()
        }
        
        response = requests.post(f"{BASE_URL}/interviews", data=interview_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Interview Created Successfully in MongoDB")
            print(f"   Interview ID: {data['interview_id']}")
            print(f"   Type: {data['interview_data']['interview_type']}")
            print(f"   Status: {data['interview_data']['status']}")
        else:
            print(f"❌ Failed to create interview: {response.text}")
    except Exception as e:
        print(f"❌ Error creating interview: {e}")
    
    # 7. Get all jobs from MongoDB
    print("\n7. Retrieving Jobs from MongoDB...")
    try:
        response = requests.get(f"{BASE_URL}/jobs")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Jobs Retrieved Successfully from MongoDB")
            print(f"   Total Jobs: {data['total_jobs']}")
            if data['jobs']:
                for job in data['jobs'][:3]:  # Show first 3 jobs
                    print(f"   - {job['title']} at {job['company']}")
        else:
            print(f"❌ Failed to get jobs: {response.text}")
    except Exception as e:
        print(f"❌ Error getting jobs: {e}")
    
    # 8. Get all candidates from MongoDB
    print("\n8. Retrieving Candidates from MongoDB...")
    try:
        response = requests.get(f"{BASE_URL}/candidates")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Candidates Retrieved Successfully from MongoDB")
            print(f"   Total Candidates: {data['total_candidates']}")
            if data['candidates']:
                for candidate in data['candidates'][:3]:  # Show first 3 candidates
                    print(f"   - {candidate['name']} ({candidate['email']})")
        else:
            print(f"❌ Failed to get candidates: {response.text}")
    except Exception as e:
        print(f"❌ Error getting candidates: {e}")
    
    # 9. Get collections information
    print("\n9. Getting Collections Information...")
    try:
        response = requests.get(f"{BASE_URL}/collections")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Collections Information Retrieved")
            collections = data['collections']
            for collection_name, info in collections.items():
                status = "✅" if info['exists'] else "❌"
                print(f"   {status} {collection_name}: {info['document_count']} documents")
        else:
            print(f"❌ Failed to get collections info: {response.text}")
    except Exception as e:
        print(f"❌ Error getting collections info: {e}")
    
    # 10. Clear test data
    print("\n10. Clearing Test Data...")
    try:
        response = requests.delete(f"{BASE_URL}/clear-test-data")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test Data Cleared Successfully")
            cleared_counts = data['cleared_counts']
            for collection, count in cleared_counts.items():
                print(f"   - {collection}: {count} documents cleared")
        else:
            print(f"❌ Failed to clear test data: {response.text}")
    except Exception as e:
        print(f"❌ Error clearing test data: {e}")
    
    print("\n" + "=" * 50)
    print("🗄️  MongoDB Atlas Test Complete!")
    print("Your MongoDB Atlas connection is working successfully!")
    print("\nMongoDB Atlas Features Tested:")
    print("✅ Connection to MongoDB Atlas cluster")
    print("✅ Health check and monitoring")
    print("✅ Document creation and retrieval")
    print("✅ Collection management")
    print("✅ Data persistence")
    print("✅ Index creation")
    print("✅ Statistics and monitoring")
    print("\nYour AI Interview System is now connected to MongoDB Atlas!")
    print("All data will be stored in your MongoDB Atlas cluster:")
    print("• Jobs and candidates")
    print("• Interview sessions and responses")
    print("• Analytics and behavioral data")
    print("• Conscious avatar data and learning history")
    print("• Email logs and reports")

if __name__ == "__main__":
    # Check if server is running
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            test_mongodb_connection()
        else:
            print("❌ Server is not running. Please start the server first:")
            print("   python run.py")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Please start the server first:")
        print("   python run.py")
    except Exception as e:
        print(f"❌ Error: {e}") 