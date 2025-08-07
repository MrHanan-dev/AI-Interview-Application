from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from typing import List, Optional, Dict, Any
import json
import asyncio
from datetime import datetime
import uuid

# from ai_services.interview_avatar import InterviewAvatar
from ai_services.advanced_avatar_simple import AdvancedAvatar
# from computer_vision.interview_analyzer import InterviewAnalyzer
from database.models import Interview, Candidate, Job
from database.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

# Initialize AI services
# interview_avatar = InterviewAvatar()
advanced_avatar = AdvancedAvatar()
# interview_analyzer = InterviewAnalyzer()

@router.post("/start")
async def start_interview(
    candidate_id: int = Form(...),
    job_id: int = Form(...),
    interview_type: str = Form("technical"),
    db: Session = Depends(get_db)
):
    """Start a new interview session"""
    try:
        # Get candidate and job details
        candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
        job = db.query(Job).filter(Job.id == job_id).first()
        
        if not candidate or not job:
            raise HTTPException(status_code=404, detail="Candidate or job not found")
        
        # Create interview session
        interview = Interview(
            candidate_id=candidate_id,
            job_id=job_id,
            status="in_progress",
            started_at=datetime.utcnow(),
            ai_avatar_used="advanced_avatar"
        )
        db.add(interview)
        db.commit()
        db.refresh(interview)
        
        # Initialize AI avatar with job context
        avatar_context = {
            "job_title": job.title,
            "job_description": job.description,
            "requirements": job.requirements,
            "interview_type": interview_type,
            "candidate_name": candidate.name,
            "candidate_skills": candidate.skills_match
        }
        
        # Generate initial greeting using advanced avatar
        avatar_response = await advanced_avatar.start_interview(
            candidate_info={"name": candidate.name, "email": candidate.email},
            job_info={"title": job.title, "company": "Tech Corp"}
        )
        
        return {
            "interview_id": interview.id,
            "status": "started",
            "greeting": avatar_response.text,
            "avatar_emotion": avatar_response.emotion.dict(),
            "candidate": {
                "id": candidate.id,
                "name": candidate.name,
                "email": candidate.email
            },
            "job": {
                "id": job.id,
                "title": job.title,
                "description": job.description
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start interview: {str(e)}")

@router.post("/process-response")
async def process_candidate_response(
    interview_id: int = Form(...),
    response_text: str = Form(...),
    audio_file: Optional[UploadFile] = File(None),
    video_frame: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Process candidate response and generate AI avatar response"""
    try:
        # Get interview session
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Process response using advanced avatar
        avatar_response = await advanced_avatar.process_candidate_response(
            candidate_text=response_text
        )
        
        # Update interview with response data
        if not interview.candidate_responses:
            interview.candidate_responses = []
        
        interview.candidate_responses.append({
            "timestamp": datetime.utcnow().isoformat(),
            "response": response_text,
            "ai_feedback": avatar_response.text,
            "avatar_emotion": avatar_response.emotion.dict()
        })
        
        db.commit()
        
        return {
            "interview_id": interview_id,
            "ai_response": avatar_response.text,
            "avatar_emotion": avatar_response.emotion.dict(),
            "voice_tone": avatar_response.voice_tone,
            "facial_expression": avatar_response.facial_expression,
            "gesture": avatar_response.gesture,
            "session_status": interview.status
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process response: {str(e)}")

@router.get("/status/{interview_id}")
async def get_interview_status(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get current interview status and progress"""
    try:
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Calculate progress based on responses
        total_responses = len(interview.candidate_responses) if interview.candidate_responses else 0
        total_questions = 10  # Default interview length
        progress = min(total_responses / total_questions * 100, 100)
        
        return {
            "interview_id": interview_id,
            "status": interview.status,
            "progress": progress,
            "started_at": interview.started_at,
            "ended_at": interview.ended_at,
            "total_responses": total_responses,
            "ai_avatar_used": interview.ai_avatar_used
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get interview status: {str(e)}")

@router.post("/end")
async def end_interview(
    interview_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """End interview session and generate final analysis"""
    try:
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Update interview status
        interview.status = "completed"
        interview.ended_at = datetime.utcnow()
        
        # Get interview summary from advanced avatar
        summary = advanced_avatar.get_interview_summary()
        
        # Update interview with final analysis
        interview.ai_feedback = json.dumps(summary)
        db.commit()
        
        return {
            "interview_id": interview_id,
            "status": "completed",
            "summary": summary,
            "duration": (interview.ended_at - interview.started_at).total_seconds() if interview.ended_at else 0
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to end interview: {str(e)}")

@router.get("/analytics/{interview_id}")
async def get_interview_analytics(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get detailed analytics for an interview session"""
    try:
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Get analytics from advanced avatar
        summary = advanced_avatar.get_interview_summary()
        
        analytics = {
            "total_responses": summary.get("total_responses", 0),
            "candidate_responses": summary.get("candidate_responses", 0),
            "avatar_responses": summary.get("avatar_responses", 0),
            "current_phase": summary.get("current_phase", "unknown"),
            "emotional_progression": summary.get("emotional_progression", []),
            "key_insights": summary.get("key_insights", []),
            "overall_score": 0.8  # Default score
        }
        
        return analytics
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get analytics: {str(e)}")

@router.get("/list")
async def list_interviews(
    status: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """List all interviews with optional filtering"""
    try:
        query = db.query(Interview)
        
        if status:
            query = query.filter(Interview.status == status)
        
        interviews = query.offset(offset).limit(limit).all()
        
        return {
            "interviews": [
                {
                    "id": interview.id,
                    "candidate_id": interview.candidate_id,
                    "job_id": interview.job_id,
                    "status": interview.status,
                    "started_at": interview.started_at,
                    "ended_at": interview.ended_at,
                    "ai_avatar_used": interview.ai_avatar_used
                }
                for interview in interviews
            ],
            "total": len(interviews)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list interviews: {str(e)}") 