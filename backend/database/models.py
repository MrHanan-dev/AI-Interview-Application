from sqlalchemy import Column, Integer, String, DateTime, Float, Text, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Optional
from .database import Base

class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    requirements = Column(JSON, nullable=False)
    skills_required = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(50), default="active")
    
    # Relationships
    candidates = relationship("Candidate", back_populates="job")
    interviews = relationship("Interview", back_populates="job")

class Candidate(Base):
    __tablename__ = "candidates"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)  # Removed unique=True and made nullable
    phone = Column(String(50))
    cv_path = Column(String(500))
    cv_score = Column(Float, default=0.0)
    skills_match = Column(JSON)
    experience_years = Column(Integer)
    education = Column(Text)
    status = Column(String(50), default="pending")  # pending, selected, interviewed, rejected
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    job = relationship("Job", back_populates="candidates")
    interviews = relationship("Interview", back_populates="candidate")
    analytics = relationship("InterviewAnalytics", back_populates="candidate")

class Interview(Base):
    __tablename__ = "interviews"
    
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    job_id = Column(Integer, ForeignKey("jobs.id"))
    interview_link = Column(String(500))
    scheduled_at = Column(DateTime)
    started_at = Column(DateTime)
    ended_at = Column(DateTime)
    status = Column(String(50), default="scheduled")  # scheduled, in_progress, completed, cancelled
    duration_minutes = Column(Integer)
    ai_avatar_used = Column(String(100))
    
    # Interview content
    questions_asked = Column(JSON)
    candidate_responses = Column(JSON)
    ai_feedback = Column(Text)
    
    # Relationships
    candidate = relationship("Candidate", back_populates="interviews")
    job = relationship("Job", back_populates="interviews")
    analytics = relationship("InterviewAnalytics", back_populates="interview")

class InterviewAnalytics(Base):
    __tablename__ = "interview_analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id"))
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    
    # Computer Vision Analytics
    eye_tracking_data = Column(JSON)  # Eye movement patterns
    confidence_score = Column(Float, default=0.0)
    confusion_detected = Column(Boolean, default=False)
    lie_detection_score = Column(Float, default=0.0)
    emotion_analysis = Column(JSON)  # Real-time emotion tracking
    
    # Behavioral Analytics
    body_language_score = Column(Float, default=0.0)
    speech_clarity = Column(Float, default=0.0)
    response_time_avg = Column(Float, default=0.0)
    engagement_level = Column(Float, default=0.0)
    
    # Technical Assessment
    technical_score = Column(Float, default=0.0)
    problem_solving_score = Column(Float, default=0.0)
    communication_score = Column(Float, default=0.0)
    
    # Overall Assessment
    overall_score = Column(Float, default=0.0)
    strengths = Column(JSON)
    weaknesses = Column(JSON)
    recommendations = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    interview = relationship("Interview", back_populates="analytics")
    candidate = relationship("Candidate", back_populates="analytics")

class EmailTemplate(Base):
    __tablename__ = "email_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    template_type = Column(String(50))  # interview_invitation, rejection, acceptance
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class EmailLog(Base):
    __tablename__ = "email_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    template_id = Column(Integer, ForeignKey("email_templates.id"))
    sent_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(50))  # sent, failed, pending
    error_message = Column(Text)

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    report_type = Column(String(50))  # final_selection, interview_summary, analytics
    generated_at = Column(DateTime, default=datetime.utcnow)
    file_path = Column(String(500))
    content = Column(JSON)
    top_candidates = Column(JSON)  # List of top 3 candidates with reasons
    status = Column(String(50), default="generated")

class SystemConfig(Base):
    __tablename__ = "system_config"
    
    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(255), unique=True, nullable=False)
    value = Column(Text)
    description = Column(Text)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow) 