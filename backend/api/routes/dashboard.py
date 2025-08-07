from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from sqlalchemy import func, desc
from sqlalchemy.orm import Session

from database.database import get_db
from database.models import Job, Candidate, Interview, InterviewAnalytics

router = APIRouter()

@router.get("/stats")
async def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    try:
        # Get basic counts
        total_jobs = db.query(Job).count()
        total_candidates = db.query(Candidate).count()
        
        # Get interview statistics
        completed_interviews = db.query(Interview).filter(
            Interview.status == "completed"
        ).count()
        
        pending_interviews = db.query(Interview).filter(
            Interview.status.in_(["started", "scheduled"])
        ).count()
        
        # Calculate top candidates (based on interview scores)
        top_candidates_query = db.query(
            Interview.candidate_id,
            func.avg(func.cast(InterviewAnalytics.ai_analysis, func.Float)).label('avg_score')
        ).join(InterviewAnalytics).filter(
            Interview.status == "completed"
        ).group_by(Interview.candidate_id).order_by(
            desc('avg_score')
        ).limit(10)
        
        top_candidates = top_candidates_query.count()
        
        # Calculate average score
        avg_score_query = db.query(
            func.avg(func.cast(InterviewAnalytics.ai_analysis, func.Float))
        ).join(Interview).filter(
            Interview.status == "completed"
        )
        
        avg_score_result = avg_score_query.first()
        average_score = avg_score_result[0] if avg_score_result[0] else 0
        
        return {
            "totalJobs": total_jobs,
            "totalCandidates": total_candidates,
            "completedInterviews": completed_interviews,
            "pendingInterviews": pending_interviews,
            "topCandidates": top_candidates,
            "averageScore": round(average_score * 100, 1) if average_score else 0
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get dashboard stats: {str(e)}")

@router.get("/recent-interviews")
async def get_recent_interviews(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get recent interview sessions"""
    try:
        recent_interviews = db.query(Interview).order_by(
            desc(Interview.start_time)
        ).limit(limit).all()
        
        interviews_data = []
        for interview in recent_interviews:
            # Get candidate and job details
            candidate = db.query(Candidate).filter(
                Candidate.id == interview.candidate_id
            ).first()
            
            job = db.query(Job).filter(
                Job.id == interview.job_id
            ).first()
            
            # Get response count
            response_count = db.query(InterviewAnalytics).filter(
                InterviewAnalytics.interview_id == interview.id
            ).count()
            
            interviews_data.append({
                "id": interview.id,
                "candidate_name": candidate.name if candidate else "Unknown",
                "candidate_email": candidate.email if candidate else "",
                "job_title": job.title if job else "Unknown",
                "status": interview.status,
                "interview_type": interview.interview_type,
                "start_time": interview.start_time,
                "response_count": response_count,
                "duration": (interview.end_time - interview.start_time).total_seconds() if interview.end_time else 0
            })
        
        return {"interviews": interviews_data}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get recent interviews: {str(e)}")

@router.get("/analytics/chart-data")
async def get_analytics_chart_data(
    days: int = 30,
    db: Session = Depends(get_db)
):
    """Get analytics data for charts"""
    try:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        # Get daily interview counts
        daily_interviews = db.query(
            func.date(Interview.start_time).label('date'),
            func.count(Interview.id).label('count')
        ).filter(
            Interview.start_time >= start_date
        ).group_by(
            func.date(Interview.start_time)
        ).order_by(
            func.date(Interview.start_time)
        ).all()
        
        # Get interview type distribution
        interview_types = db.query(
            Interview.interview_type,
            func.count(Interview.id).label('count')
        ).filter(
            Interview.start_time >= start_date
        ).group_by(
            Interview.interview_type
        ).all()
        
        # Get average scores over time
        daily_scores = db.query(
            func.date(Interview.start_time).label('date'),
            func.avg(func.cast(InterviewAnalytics.ai_analysis, func.Float)).label('avg_score')
        ).join(InterviewAnalytics).filter(
            Interview.start_time >= start_date,
            Interview.status == "completed"
        ).group_by(
            func.date(Interview.start_time)
        ).order_by(
            func.date(Interview.start_time)
        ).all()
        
        return {
            "dailyInterviews": [
                {"date": str(day.date), "count": day.count}
                for day in daily_interviews
            ],
            "interviewTypes": [
                {"type": it.interview_type, "count": it.count}
                for it in interview_types
            ],
            "dailyScores": [
                {"date": str(day.date), "score": round(day.avg_score * 100, 1) if day.avg_score else 0}
                for day in daily_scores
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get analytics data: {str(e)}")

@router.get("/top-candidates")
async def get_top_candidates(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get top performing candidates"""
    try:
        # Get candidates with highest average scores
        top_candidates = db.query(
            Candidate.id,
            Candidate.name,
            Candidate.email,
            func.avg(func.cast(InterviewAnalytics.ai_analysis, func.Float)).label('avg_score'),
            func.count(Interview.id).label('interview_count')
        ).join(Interview).join(InterviewAnalytics).filter(
            Interview.status == "completed"
        ).group_by(
            Candidate.id,
            Candidate.name,
            Candidate.email
        ).order_by(
            desc('avg_score')
        ).limit(limit).all()
        
        candidates_data = []
        for candidate in top_candidates:
            # Get latest job applied for
            latest_interview = db.query(Interview).filter(
                Interview.candidate_id == candidate.id
            ).order_by(desc(Interview.start_time)).first()
            
            job_title = "Unknown"
            if latest_interview:
                job = db.query(Job).filter(Job.id == latest_interview.job_id).first()
                if job:
                    job_title = job.title
            
            candidates_data.append({
                "id": candidate.id,
                "name": candidate.name,
                "email": candidate.email,
                "averageScore": round(candidate.avg_score * 100, 1) if candidate.avg_score else 0,
                "interviewCount": candidate.interview_count,
                "latestJob": job_title
            })
        
        return {"candidates": candidates_data}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get top candidates: {str(e)}")

@router.get("/job-statistics")
async def get_job_statistics(
    db: Session = Depends(get_db)
):
    """Get statistics by job"""
    try:
        job_stats = db.query(
            Job.id,
            Job.title,
            func.count(Interview.id).label('interview_count'),
            func.avg(func.cast(InterviewAnalytics.ai_analysis, func.Float)).label('avg_score')
        ).join(Interview).join(InterviewAnalytics).filter(
            Interview.status == "completed"
        ).group_by(
            Job.id,
            Job.title
        ).order_by(
            desc('interview_count')
        ).all()
        
        return {
            "jobs": [
                {
                    "id": job.id,
                    "title": job.title,
                    "interviewCount": job.interview_count,
                    "averageScore": round(job.avg_score * 100, 1) if job.avg_score else 0
                }
                for job in job_stats
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get job statistics: {str(e)}")

@router.get("/performance-metrics")
async def get_performance_metrics(
    db: Session = Depends(get_db)
):
    """Get system performance metrics"""
    try:
        # Calculate various performance metrics
        total_interviews = db.query(Interview).count()
        completed_interviews = db.query(Interview).filter(
            Interview.status == "completed"
        ).count()
        
        # Average interview duration
        completed_interviews_with_duration = db.query(Interview).filter(
            Interview.status == "completed",
            Interview.end_time.isnot(None)
        ).all()
        
        total_duration = sum([
            (interview.end_time - interview.start_time).total_seconds()
            for interview in completed_interviews_with_duration
        ])
        
        avg_duration = total_duration / len(completed_interviews_with_duration) if completed_interviews_with_duration else 0
        
        # Success rate (interviews with score > 70%)
        successful_interviews = db.query(Interview).join(InterviewAnalytics).filter(
            Interview.status == "completed",
            func.cast(InterviewAnalytics.ai_analysis, func.Float) > 0.7
        ).distinct().count()
        
        success_rate = (successful_interviews / completed_interviews * 100) if completed_interviews > 0 else 0
        
        return {
            "totalInterviews": total_interviews,
            "completedInterviews": completed_interviews,
            "completionRate": (completed_interviews / total_interviews * 100) if total_interviews > 0 else 0,
            "averageDuration": round(avg_duration / 60, 1),  # in minutes
            "successRate": round(success_rate, 1),
            "activeInterviews": db.query(Interview).filter(
                Interview.status == "started"
            ).count()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get performance metrics: {str(e)}") 