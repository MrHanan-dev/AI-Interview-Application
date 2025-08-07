from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Depends
from fastapi.responses import JSONResponse
from typing import List, Dict, Optional
import os
import tempfile
import shutil
from pathlib import Path
import logging

from ai_services.cv_analyzer import CVAnalyzer
from database.database import get_db
from database.models import Job, Candidate
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

# Initialize CV analyzer
cv_analyzer = CVAnalyzer(openai_api_key=os.getenv("OPENAI_API_KEY"))

@router.post("/upload-job-description")
async def upload_job_description(
    job_title: str = Form(...),
    job_description: str = Form(...),
    requirements: str = Form(default=""),
    skills_required: str = Form(default=""),
    db: Session = Depends(get_db)
):
    """Upload and process job description"""
    try:
        # Parse requirements and skills (handle empty strings)
        requirements_list = [req.strip() for req in requirements.split(',') if req.strip()] if requirements else []
        skills_list = [skill.strip() for skill in skills_required.split(',') if skill.strip()] if skills_required else []
        
        # Create job record
        job = Job(
            title=job_title,
            description=job_description,
            requirements=requirements_list,
            skills_required=skills_list,
            status="active"
        )
        
        db.add(job)
        db.commit()
        db.refresh(job)
        
        logger.info(f"Job description uploaded: {job_title}")
        
        return {
            "success": True,
            "job_id": job.id,
            "message": "Job description uploaded successfully"
        }
        
    except Exception as e:
        logger.error(f"Error uploading job description: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload-cvs")
async def upload_cvs(
    job_id: int = Form(...),
    cv_files: List[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    """Upload multiple CV files for analysis"""
    try:
        # Verify job exists or create a default one
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            # Create a default job if none exists
            default_job = Job(
                id=job_id,
                title="Default Job Position",
                description="AI-powered position requiring technical skills and experience",
                requirements=["Bachelor's degree", "Technical skills", "Communication skills"],
                skills_required=["Programming", "Problem Solving", "Team Work"],
                status="active"
            )
            db.add(default_job)
            db.commit()
            db.refresh(default_job)
            job = default_job
            logger.info(f"Created default job with ID {job_id}")
        
        # Create temporary directory for CV files
        temp_dir = Path(tempfile.mkdtemp())
        cv_file_paths = []
        
        # Save uploaded files
        for cv_file in cv_files:
            if cv_file.filename:
                file_path = temp_dir / cv_file.filename
                with open(file_path, "wb") as buffer:
                    shutil.copyfileobj(cv_file.file, buffer)
                cv_file_paths.append(str(file_path))
        
        logger.info(f"Uploaded {len(cv_file_paths)} CV files for job {job_id}")
        
        return {
            "success": True,
            "job_id": job_id,
            "cv_count": len(cv_file_paths),
            "cv_files": cv_file_paths,
            "message": f"Successfully uploaded {len(cv_file_paths)} CV files"
        }
        
    except Exception as e:
        logger.error(f"Error uploading CVs: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze-candidates")
async def analyze_candidates(
    job_id: int = Form(...),
    cv_file_paths: List[str] = Form(...),
    db: Session = Depends(get_db)
):
    """Analyze CVs and select top candidates"""
    try:
        # Get job description
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        # Prepare job description text
        job_description = f"""
        Title: {job.title}
        Description: {job.description}
        Requirements: {', '.join(job.requirements)}
        Skills Required: {', '.join(job.skills_required)}
        """
        
        # Analyze CVs
        analysis_result = cv_analyzer.analyze_cv_batch(job_description, cv_file_paths)
        
        # Handle empty results
        if not analysis_result["top_candidates"]:
            logger.warning("No candidates found in analysis result")
            return {
                "success": True,
                "job_id": job_id,
                "total_candidates": 0,
                "top_candidates": [],
                "analysis_summary": {
                    "total_candidates": 0,
                    "high_score_candidates": 0,
                    "experienced_candidates": 0,
                    "selected_candidates": 0,
                    "average_score": 0.0,
                    "average_experience": 0.0
                },
                "message": "No candidates found in uploaded CVs"
            }
        
        # Save top candidates to database with improved data handling
        top_candidates = []
        for cv_data, score in analysis_result["top_candidates"]:
            # Clean and validate extracted data
            name = cv_data.name if cv_data.name and cv_data.name != "Unknown" else "Unknown"
            email = cv_data.email if cv_data.email and cv_data.email.strip() else None  # Use None instead of empty string
            phone = cv_data.phone if cv_data.phone and cv_data.phone.strip() else None
            experience_years = max(0, cv_data.experience_years)  # Ensure non-negative
            
            # Convert score to percentage and ensure it's reasonable
            score_percentage = min(100.0, max(0.0, score * 100))
            
            # Check if candidate already exists for this job
            existing_candidate = db.query(Candidate).filter(
                Candidate.job_id == job_id,
                Candidate.name == name
            ).first()
            
            if existing_candidate:
                # Update existing candidate
                existing_candidate.cv_score = score_percentage
                existing_candidate.skills_match = cv_data.skills
                existing_candidate.experience_years = experience_years
                existing_candidate.education = cv_data.education
                existing_candidate.status = "selected"
                
                candidate_data = {
                    "id": existing_candidate.id,
                    "name": existing_candidate.name,
                    "email": existing_candidate.email,
                    "phone": existing_candidate.phone,
                    "score": score_percentage,
                    "skills": cv_data.skills,
                    "experience_years": experience_years,
                    "education": cv_data.education,
                    "cv_score": score_percentage,
                    "status": "selected"
                }
            else:
                # Create new candidate
                candidate = Candidate(
                    job_id=job_id,
                    name=name,
                    email=email,
                    phone=phone,
                    cv_path=cv_data.raw_text[:500] if cv_data.raw_text else "",  # Store first 500 chars as path
                    cv_score=score_percentage,  # Store as percentage
                    skills_match=cv_data.skills,
                    experience_years=experience_years,
                    education=cv_data.education,
                    status="selected"
                )
                
                db.add(candidate)
                db.flush()  # Get the ID without committing
                
                # Prepare candidate data for response
                candidate_data = {
                    "id": candidate.id,
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "experience": experience_years,  # Frontend expects 'experience'
                    "skills": cv_data.skills,
                    "score": score_percentage,
                    "status": "selected",
                    "experience_years": experience_years,  # Keep for backward compatibility
                    "education": cv_data.education,
                    "cv_score": score_percentage
                }
            
            top_candidates.append(candidate_data)
        
        db.commit()
        
        # Calculate statistics for better insights
        total_candidates = len(top_candidates)
        high_score_count = len([c for c in top_candidates if c["score"] >= 80])
        experienced_count = len([c for c in top_candidates if c["experience_years"] >= 5])
        selected_count = len([c for c in top_candidates if c["status"] == "selected"])
        
        logger.info(f"Analysis complete: {len(top_candidates)} top candidates selected")
        logger.info(f"High score candidates: {high_score_count}, Experienced candidates: {experienced_count}")
        
        return {
            "success": True,
            "job_id": job_id,
            "total_candidates": total_candidates,
            "top_candidates": top_candidates,
            "analysis_summary": {
                "total_candidates": total_candidates,
                "high_score_candidates": high_score_count,
                "experienced_candidates": experienced_count,
                "selected_candidates": selected_count,
                "average_score": sum(c["score"] for c in top_candidates) / total_candidates if total_candidates > 0 else 0,
                "average_experience": sum(c["experience_years"] for c in top_candidates) / total_candidates if total_candidates > 0 else 0
            },
            "message": f"Successfully analyzed {total_candidates} candidates"
        }
        
    except Exception as e:
        logger.error(f"Error analyzing candidates: {e}")
        db.rollback()  # Rollback on error
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/job/{job_id}")
async def get_job_details(job_id: int, db: Session = Depends(get_db)):
    """Get job details and associated candidates"""
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        candidates = db.query(Candidate).filter(Candidate.job_id == job_id).all()
        
        return {
            "job": {
                "id": job.id,
                "title": job.title,
                "description": job.description,
                "requirements": job.requirements,
                "skills_required": job.skills_required,
                "status": job.status,
                "created_at": job.created_at
            },
            "candidates": [
                {
                    "id": candidate.id,
                    "name": candidate.name,
                    "email": candidate.email,
                    "phone": candidate.phone,  # Add phone field
                    "cv_score": candidate.cv_score,
                    "status": candidate.status,
                    "experience_years": candidate.experience_years,
                    "experience": candidate.experience_years  # Add experience field for frontend
                }
                for candidate in candidates
            ],
            "total_candidates": len(candidates)
        }
        
    except Exception as e:
        logger.error(f"Error getting job details: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/jobs")
async def get_all_jobs(db: Session = Depends(get_db)):
    """Get all jobs"""
    try:
        jobs = db.query(Job).all()
        
        return {
            "jobs": [
                {
                    "id": job.id,
                    "title": job.title,
                    "status": job.status,
                    "created_at": job.created_at
                }
                for job in jobs
            ]
        }
        
    except Exception as e:
        logger.error(f"Error getting jobs: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/job/{job_id}")
async def delete_job(job_id: int, db: Session = Depends(get_db)):
    """Delete a job and its associated candidates"""
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        # Delete associated candidates
        db.query(Candidate).filter(Candidate.job_id == job_id).delete()
        
        # Delete job
        db.delete(job)
        db.commit()
        
        logger.info(f"Job {job_id} deleted successfully")
        
        return {
            "success": True,
            "message": "Job and associated candidates deleted successfully"
        }
        
    except Exception as e:
        logger.error(f"Error deleting job: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analysis-status/{job_id}")
async def get_analysis_status(job_id: int, db: Session = Depends(get_db)):
    """Get the status of CV analysis for a job"""
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        candidates = db.query(Candidate).filter(Candidate.job_id == job_id).all()
        
        selected_candidates = [c for c in candidates if c.status == "selected"]
        interviewed_candidates = [c for c in candidates if c.status == "interviewed"]
        
        return {
            "job_id": job_id,
            "job_title": job.title,
            "total_candidates": len(candidates),
            "selected_candidates": len(selected_candidates),
            "interviewed_candidates": len(interviewed_candidates),
            "analysis_complete": len(selected_candidates) > 0,
            "status": "completed" if len(selected_candidates) > 0 else "in_progress"
        }
        
    except Exception as e:
        logger.error(f"Error getting analysis status: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 