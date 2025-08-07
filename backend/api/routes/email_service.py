from fastapi import APIRouter, HTTPException, Depends, Form
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import json
import asyncio

from email_service.email_sender import EmailSender
from database.models import Candidate, Interview, Job
from database.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

# Initialize email sender
email_sender = EmailSender()

@router.post("/send-invitation")
async def send_interview_invitation(
    candidate_id: int = Form(...),
    job_id: int = Form(...),
    interview_type: str = Form("technical"),
    scheduled_time: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Send interview invitation to a candidate"""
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
            interview_type=interview_type,
            status="scheduled",
            start_time=datetime.utcnow()
        )
        db.add(interview)
        db.commit()
        db.refresh(interview)
        
        # Prepare email data
        email_data = {
            "candidate_name": candidate.name,
            "candidate_email": candidate.email,
            "job_title": job.title,
            "company_name": job.company_name if hasattr(job, 'company_name') else "Our Company",
            "interview_type": interview_type,
            "scheduled_time": scheduled_time,
            "interview_id": interview.id,
            "interview_link": f"https://interview.example.com/interview/{interview.id}"
        }
        
        # Send invitation email
        email_result = await email_sender.send_interview_invitation(email_data)
        
        return {
            "interview_id": interview.id,
            "candidate_email": candidate.email,
            "email_sent": email_result["success"],
            "message": email_result["message"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send invitation: {str(e)}")

@router.post("/send-bulk-invitations")
async def send_bulk_invitations(
    candidate_ids: str = Form(...),  # JSON array of candidate IDs
    job_id: int = Form(...),
    interview_type: str = Form("technical"),
    scheduled_time: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Send interview invitations to multiple candidates"""
    try:
        # Parse candidate IDs
        try:
            candidate_id_list = json.loads(candidate_ids)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid candidate IDs format")
        
        # Get job details
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        # Get candidates
        candidates = db.query(Candidate).filter(Candidate.id.in_(candidate_id_list)).all()
        if not candidates:
            raise HTTPException(status_code=404, detail="No candidates found")
        
        results = []
        for candidate in candidates:
            try:
                # Create interview session
                interview = Interview(
                    candidate_id=candidate.id,
                    job_id=job_id,
                    interview_type=interview_type,
                    status="scheduled",
                    start_time=datetime.utcnow()
                )
                db.add(interview)
                db.commit()
                db.refresh(interview)
                
                # Prepare email data
                email_data = {
                    "candidate_name": candidate.name,
                    "candidate_email": candidate.email,
                    "job_title": job.title,
                    "company_name": job.company_name if hasattr(job, 'company_name') else "Our Company",
                    "interview_type": interview_type,
                    "scheduled_time": scheduled_time,
                    "interview_id": interview.id,
                    "interview_link": f"https://interview.example.com/interview/{interview.id}"
                }
                
                # Send invitation email
                email_result = await email_sender.send_interview_invitation(email_data)
                
                results.append({
                    "candidate_id": candidate.id,
                    "candidate_email": candidate.email,
                    "interview_id": interview.id,
                    "email_sent": email_result["success"],
                    "message": email_result["message"]
                })
                
            except Exception as e:
                results.append({
                    "candidate_id": candidate.id,
                    "candidate_email": candidate.email,
                    "interview_id": None,
                    "email_sent": False,
                    "message": str(e)
                })
        
        return {
            "total_candidates": len(candidates),
            "successful_invitations": len([r for r in results if r["email_sent"]]),
            "failed_invitations": len([r for r in results if not r["email_sent"]]),
            "results": results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send bulk invitations: {str(e)}")

@router.post("/send-reminder")
async def send_interview_reminder(
    interview_id: int = Form(...),
    reminder_type: str = Form("24h"),  # 24h, 1h, 15min
    db: Session = Depends(get_db)
):
    """Send interview reminder to candidate"""
    try:
        # Get interview details
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
        job = db.query(Job).filter(Job.id == interview.job_id).first()
        
        if not candidate or not job:
            raise HTTPException(status_code=404, detail="Candidate or job not found")
        
        # Prepare reminder email data
        email_data = {
            "candidate_name": candidate.name,
            "candidate_email": candidate.email,
            "job_title": job.title,
            "interview_type": interview.interview_type,
            "interview_id": interview.id,
            "interview_link": f"https://interview.example.com/interview/{interview.id}",
            "reminder_type": reminder_type
        }
        
        # Send reminder email
        email_result = await email_sender.send_interview_reminder(email_data)
        
        return {
            "interview_id": interview_id,
            "candidate_email": candidate.email,
            "reminder_type": reminder_type,
            "email_sent": email_result["success"],
            "message": email_result["message"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send reminder: {str(e)}")

@router.post("/send-results")
async def send_interview_results(
    interview_id: int = Form(...),
    include_report: bool = Form(True),
    db: Session = Depends(get_db)
):
    """Send interview results to candidate"""
    try:
        # Get interview details
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        if interview.status != "completed":
            raise HTTPException(status_code=400, detail="Interview not completed")
        
        candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
        job = db.query(Job).filter(Job.id == interview.job_id).first()
        
        if not candidate or not job:
            raise HTTPException(status_code=404, detail="Candidate or job not found")
        
        # Get interview results
        interview_responses = db.query(InterviewResponse).filter(
            InterviewResponse.interview_id == interview_id
        ).all()
        
        # Calculate overall score
        total_score = 0
        response_count = 0
        for response in interview_responses:
            if response.ai_analysis:
                try:
                    analysis_data = json.loads(response.ai_analysis)
                    score = analysis_data.get("score", 0)
                    total_score += score
                    response_count += 1
                except json.JSONDecodeError:
                    continue
        
        overall_score = (total_score / response_count * 100) if response_count > 0 else 0
        
        # Prepare results email data
        email_data = {
            "candidate_name": candidate.name,
            "candidate_email": candidate.email,
            "job_title": job.title,
            "interview_type": interview.interview_type,
            "overall_score": round(overall_score, 1),
            "interview_duration": (interview.end_time - interview.start_time).total_seconds() / 60,
            "total_questions": response_count,
            "include_report": include_report,
            "interview_id": interview_id
        }
        
        # Send results email
        email_result = await email_sender.send_interview_results(email_data)
        
        return {
            "interview_id": interview_id,
            "candidate_email": candidate.email,
            "overall_score": overall_score,
            "email_sent": email_result["success"],
            "message": email_result["message"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send results: {str(e)}")

@router.post("/send-follow-up")
async def send_follow_up_email(
    interview_id: int = Form(...),
    follow_up_type: str = Form("thank_you"),  # thank_you, feedback_request, next_steps
    custom_message: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Send follow-up email after interview"""
    try:
        # Get interview details
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
        job = db.query(Job).filter(Job.id == interview.job_id).first()
        
        if not candidate or not job:
            raise HTTPException(status_code=404, detail="Candidate or job not found")
        
        # Prepare follow-up email data
        email_data = {
            "candidate_name": candidate.name,
            "candidate_email": candidate.email,
            "job_title": job.title,
            "interview_type": interview.interview_type,
            "follow_up_type": follow_up_type,
            "custom_message": custom_message,
            "interview_id": interview_id
        }
        
        # Send follow-up email
        email_result = await email_sender.send_follow_up_email(email_data)
        
        return {
            "interview_id": interview_id,
            "candidate_email": candidate.email,
            "follow_up_type": follow_up_type,
            "email_sent": email_result["success"],
            "message": email_result["message"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send follow-up: {str(e)}")

@router.get("/email-templates")
async def get_email_templates():
    """Get available email templates"""
    try:
        templates = [
            {
                "id": "interview_invitation",
                "name": "Interview Invitation",
                "subject": "Interview Invitation - {job_title}",
                "description": "Standard interview invitation email"
            },
            {
                "id": "interview_reminder",
                "name": "Interview Reminder",
                "subject": "Reminder: Your Interview Tomorrow",
                "description": "Reminder email sent before interview"
            },
            {
                "id": "interview_results",
                "name": "Interview Results",
                "subject": "Your Interview Results - {job_title}",
                "description": "Results and feedback email"
            },
            {
                "id": "thank_you",
                "name": "Thank You",
                "subject": "Thank You for Your Interview",
                "description": "Thank you email after interview"
            },
            {
                "id": "feedback_request",
                "name": "Feedback Request",
                "subject": "We'd Love Your Feedback",
                "description": "Request for candidate feedback"
            }
        ]
        
        return {"templates": templates}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get email templates: {str(e)}")

@router.get("/email-status/{interview_id}")
async def get_email_status(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get email communication status for an interview"""
    try:
        # Get interview details
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
        
        # This would typically query an email_log table
        # For now, return mock data
        email_status = {
            "interview_id": interview_id,
            "candidate_email": candidate.email if candidate else "Unknown",
            "emails_sent": [
                {
                    "type": "invitation",
                    "sent_at": interview.start_time.isoformat(),
                    "status": "sent"
                }
            ],
            "pending_emails": [],
            "failed_emails": []
        }
        
        # Add reminder if interview is scheduled
        if interview.status == "scheduled":
            email_status["pending_emails"].append({
                "type": "reminder",
                "scheduled_for": (interview.start_time - timedelta(hours=24)).isoformat()
            })
        
        # Add results email if completed
        if interview.status == "completed":
            email_status["pending_emails"].append({
                "type": "results",
                "scheduled_for": interview.end_time.isoformat()
            })
        
        return email_status
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get email status: {str(e)}") 