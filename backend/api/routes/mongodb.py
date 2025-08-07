from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Dict, List, Any
import logging
from datetime import datetime

from database.database import get_db
from database.mongodb_database import (
    mongodb_manager, 
    MongoDBOperations, 
    get_database_stats,
    health_check,
    Collections,
    JobModel,
    CandidateModel,
    InterviewModel
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/mongodb", tags=["MongoDB"])

# Initialize MongoDB operations
mongodb_ops = MongoDBOperations()

@router.get("/health")
async def get_mongodb_health():
    """Check MongoDB Atlas health"""
    try:
        health_status = health_check()
        return {
            "mongodb_health": health_status,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error checking MongoDB health: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to check MongoDB health: {str(e)}")

@router.get("/stats")
async def get_mongodb_stats():
    """Get MongoDB Atlas statistics"""
    try:
        stats = get_database_stats()
        return {
            "mongodb_stats": stats,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error getting MongoDB stats: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get MongoDB stats: {str(e)}")

@router.post("/test-connection")
async def test_mongodb_connection():
    """Test MongoDB Atlas connection"""
    try:
        # Test connection
        if mongodb_manager.connect():
            # Test basic operations
            test_data = {
                "test": True,
                "timestamp": datetime.utcnow(),
                "message": "MongoDB Atlas connection test successful"
            }
            
            # Insert test document
            test_collection = mongodb_manager.get_collection("test_connection")
            result = test_collection.insert_one(test_data)
            
            # Get the inserted document
            inserted_doc = test_collection.find_one({"_id": result.inserted_id})
            
            # Clean up test document
            test_collection.delete_one({"_id": result.inserted_id})
            
            return {
                "status": "success",
                "message": "MongoDB Atlas connection test successful",
                "test_document_id": str(result.inserted_id),
                "timestamp": datetime.now().isoformat()
            }
        else:
            raise Exception("Failed to connect to MongoDB Atlas")
            
    except Exception as e:
        logger.error(f"Error testing MongoDB connection: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to test MongoDB connection: {str(e)}")

@router.post("/jobs")
async def create_job_mongodb(
    title: str,
    company: str,
    description: str,
    requirements: str,
    location: str = "",
    salary_range: str = "",
    job_type: str = "full-time"
):
    """Create a job in MongoDB"""
    try:
        # Parse requirements string to list
        requirements_list = [req.strip() for req in requirements.split(",")]
        
        # Create job document
        job_data = JobModel.create_job(
            title=title,
            company=company,
            description=description,
            requirements=requirements_list,
            location=location,
            salary_range=salary_range,
            job_type=job_type
        )
        
        # Save to MongoDB
        job_id = mongodb_ops.create_job(job_data)
        
        return {
            "status": "success",
            "message": "Job created successfully in MongoDB",
            "job_id": job_id,
            "job_data": job_data,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error creating job in MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create job: {str(e)}")

@router.get("/jobs")
async def get_jobs_mongodb():
    """Get all jobs from MongoDB"""
    try:
        jobs = mongodb_ops.get_all_jobs()
        
        return {
            "status": "success",
            "jobs": jobs,
            "total_jobs": len(jobs),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting jobs from MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get jobs: {str(e)}")

@router.post("/candidates")
async def create_candidate_mongodb(
    name: str,
    email: str,
    phone: str = "",
    resume_url: str = "",
    skills: str = "",
    experience_years: int = 0
):
    """Create a candidate in MongoDB"""
    try:
        # Parse skills string to list
        skills_list = [skill.strip() for skill in skills.split(",")] if skills else []
        
        # Create candidate document
        candidate_data = CandidateModel.create_candidate(
            name=name,
            email=email,
            phone=phone,
            resume_url=resume_url,
            skills=skills_list,
            experience_years=experience_years
        )
        
        # Save to MongoDB
        candidate_id = mongodb_ops.create_candidate(candidate_data)
        
        return {
            "status": "success",
            "message": "Candidate created successfully in MongoDB",
            "candidate_id": candidate_id,
            "candidate_data": candidate_data,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error creating candidate in MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create candidate: {str(e)}")

@router.get("/candidates")
async def get_candidates_mongodb():
    """Get all candidates from MongoDB"""
    try:
        candidates = mongodb_ops.get_all_candidates()
        
        return {
            "status": "success",
            "candidates": candidates,
            "total_candidates": len(candidates),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting candidates from MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get candidates: {str(e)}")

@router.post("/interviews")
async def create_interview_mongodb(
    candidate_id: str,
    job_id: str,
    interview_type: str = "technical",
    interviewer_id: str = "",
    scheduled_at: str = ""
):
    """Create an interview in MongoDB"""
    try:
        # Parse scheduled_at if provided
        scheduled_datetime = None
        if scheduled_at:
            try:
                scheduled_datetime = datetime.fromisoformat(scheduled_at.replace('Z', '+00:00'))
            except:
                scheduled_datetime = datetime.utcnow()
        
        # Create interview document
        interview_data = InterviewModel.create_interview(
            candidate_id=candidate_id,
            job_id=job_id,
            interview_type=interview_type,
            interviewer_id=interviewer_id,
            scheduled_at=scheduled_datetime
        )
        
        # Save to MongoDB
        interview_id = mongodb_ops.create_interview(interview_data)
        
        return {
            "status": "success",
            "message": "Interview created successfully in MongoDB",
            "interview_id": interview_id,
            "interview_data": interview_data,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error creating interview in MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create interview: {str(e)}")

@router.get("/interviews")
async def get_interviews_mongodb():
    """Get all interviews from MongoDB"""
    try:
        interviews = mongodb_ops.get_all_interviews()
        
        return {
            "status": "success",
            "interviews": interviews,
            "total_interviews": len(interviews),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting interviews from MongoDB: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get interviews: {str(e)}")

@router.get("/collections")
async def get_collections_info():
    """Get information about MongoDB collections"""
    try:
        collections_info = {}
        
        # Get collection names
        collection_names = [
            Collections.JOBS,
            Collections.CANDIDATES,
            Collections.INTERVIEWS,
            Collections.INTERVIEW_RESPONSES,
            Collections.ANALYTICS,
            Collections.CONSCIOUS_AVATAR,
            Collections.KNOWLEDGE_BASE,
            Collections.LEARNING_HISTORY
        ]
        
        for collection_name in collection_names:
            try:
                collection = mongodb_manager.get_collection(collection_name)
                count = collection.count_documents({})
                collections_info[collection_name] = {
                    "document_count": count,
                    "exists": True
                }
            except Exception as e:
                collections_info[collection_name] = {
                    "document_count": 0,
                    "exists": False,
                    "error": str(e)
                }
        
        return {
            "status": "success",
            "collections": collections_info,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting collections info: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get collections info: {str(e)}")

@router.delete("/clear-test-data")
async def clear_test_data():
    """Clear test data from MongoDB collections"""
    try:
        collections_to_clear = [
            Collections.JOBS,
            Collections.CANDIDATES,
            Collections.INTERVIEWS,
            Collections.INTERVIEW_RESPONSES,
            Collections.ANALYTICS
        ]
        
        cleared_counts = {}
        
        for collection_name in collections_to_clear:
            try:
                collection = mongodb_manager.get_collection(collection_name)
                # Delete documents created in the last hour (test data)
                from datetime import timedelta
                one_hour_ago = datetime.utcnow() - timedelta(hours=1)
                
                result = collection.delete_many({
                    "created_at": {"$gte": one_hour_ago}
                })
                
                cleared_counts[collection_name] = result.deleted_count
                
            except Exception as e:
                cleared_counts[collection_name] = f"Error: {str(e)}"
        
        return {
            "status": "success",
            "message": "Test data cleared from MongoDB collections",
            "cleared_counts": cleared_counts,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error clearing test data: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to clear test data: {str(e)}") 