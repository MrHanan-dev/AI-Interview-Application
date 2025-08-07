from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from typing import List, Optional, Dict, Any
import json
import cv2
import numpy as np
from datetime import datetime
import asyncio

from computer_vision.interview_analyzer import InterviewAnalyzer
from database.models import Interview, InterviewResponse
from database.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import desc

router = APIRouter()

# Initialize computer vision analyzer
interview_analyzer = InterviewAnalyzer()

@router.post("/analyze-frame")
async def analyze_video_frame(
    interview_id: int = Form(...),
    video_frame: UploadFile = File(...),
    timestamp: Optional[float] = Form(None),
    db: Session = Depends(get_db)
):
    """Analyze a single video frame for behavioral analysis"""
    try:
        # Verify interview exists
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Read and process the video frame
        frame_data = await video_frame.read()
        frame_array = np.frombuffer(frame_data, np.uint8)
        frame = cv2.imdecode(frame_array, cv2.IMREAD_COLOR)
        
        if frame is None:
            raise HTTPException(status_code=400, detail="Invalid video frame")
        
        # Analyze the frame
        analysis_result = await interview_analyzer.analyze_frame(
            frame,
            interview_id,
            timestamp
        )
        
        # Save analysis to database
        if analysis_result:
            interview_response = InterviewResponse(
                interview_id=interview_id,
                response_text="",  # No text response for video analysis
                vision_analysis=json.dumps(analysis_result),
                timestamp=datetime.utcnow()
            )
            db.add(interview_response)
            db.commit()
        
        return {
            "interview_id": interview_id,
            "analysis": analysis_result,
            "timestamp": timestamp or datetime.utcnow().timestamp()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze frame: {str(e)}")

@router.post("/analyze-stream")
async def analyze_video_stream(
    interview_id: int = Form(...),
    video_chunk: UploadFile = File(...),
    chunk_index: int = Form(...),
    total_chunks: int = Form(...),
    db: Session = Depends(get_db)
):
    """Analyze a video stream chunk for real-time analysis"""
    try:
        # Verify interview exists
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Process video chunk
        chunk_data = await video_chunk.read()
        
        # Analyze the video chunk
        analysis_result = await interview_analyzer.analyze_video_chunk(
            chunk_data,
            interview_id,
            chunk_index,
            total_chunks
        )
        
        return {
            "interview_id": interview_id,
            "chunk_index": chunk_index,
            "analysis": analysis_result,
            "processed": True
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze video stream: {str(e)}")

@router.get("/analytics/{interview_id}")
async def get_interview_analytics(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get comprehensive analytics for an interview session"""
    try:
        # Verify interview exists
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Get all vision analysis data
        vision_responses = db.query(InterviewResponse).filter(
            InterviewResponse.interview_id == interview_id,
            InterviewResponse.vision_analysis.isnot(None)
        ).order_by(InterviewResponse.timestamp).all()
        
        # Aggregate analytics
        analytics = {
            "interview_id": interview_id,
            "total_frames": len(vision_responses),
            "emotion_timeline": [],
            "confidence_timeline": [],
            "attention_timeline": [],
            "eye_contact_metrics": [],
            "gesture_analysis": [],
            "overall_metrics": {
                "average_confidence": 0,
                "average_attention": 0,
                "dominant_emotion": "neutral",
                "eye_contact_percentage": 0,
                "gesture_frequency": 0
            }
        }
        
        if vision_responses:
            # Process each vision analysis
            confidence_scores = []
            attention_scores = []
            emotions = []
            eye_contact_scores = []
            gesture_counts = []
            
            for response in vision_responses:
                try:
                    vision_data = json.loads(response.vision_analysis)
                    
                    # Extract metrics
                    confidence = vision_data.get("confidence", 0)
                    attention = vision_data.get("attention", 0)
                    emotion = vision_data.get("emotion", "neutral")
                    eye_contact = vision_data.get("eye_contact", 0)
                    gestures = vision_data.get("gestures", [])
                    
                    # Add to timelines
                    timestamp = response.timestamp.timestamp()
                    analytics["emotion_timeline"].append({
                        "timestamp": timestamp,
                        "emotion": emotion
                    })
                    analytics["confidence_timeline"].append({
                        "timestamp": timestamp,
                        "confidence": confidence
                    })
                    analytics["attention_timeline"].append({
                        "timestamp": timestamp,
                        "attention": attention
                    })
                    analytics["eye_contact_metrics"].append({
                        "timestamp": timestamp,
                        "eye_contact": eye_contact
                    })
                    analytics["gesture_analysis"].append({
                        "timestamp": timestamp,
                        "gestures": gestures
                    })
                    
                    # Collect for averages
                    confidence_scores.append(confidence)
                    attention_scores.append(attention)
                    emotions.append(emotion)
                    eye_contact_scores.append(eye_contact)
                    gesture_counts.append(len(gestures))
                    
                except json.JSONDecodeError:
                    continue
            
            # Calculate overall metrics
            if confidence_scores:
                analytics["overall_metrics"]["average_confidence"] = sum(confidence_scores) / len(confidence_scores)
            if attention_scores:
                analytics["overall_metrics"]["average_attention"] = sum(attention_scores) / len(attention_scores)
            if eye_contact_scores:
                analytics["overall_metrics"]["eye_contact_percentage"] = sum(eye_contact_scores) / len(eye_contact_scores)
            if gesture_counts:
                analytics["overall_metrics"]["gesture_frequency"] = sum(gesture_counts) / len(gesture_counts)
            
            # Find dominant emotion
            if emotions:
                emotion_counts = {}
                for emotion in emotions:
                    emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
                analytics["overall_metrics"]["dominant_emotion"] = max(emotion_counts, key=emotion_counts.get)
        
        return analytics
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get analytics: {str(e)}")

@router.get("/real-time-metrics/{interview_id}")
async def get_real_time_metrics(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get real-time metrics for ongoing interview"""
    try:
        # Verify interview exists and is active
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        if interview.status not in ["started", "active"]:
            raise HTTPException(status_code=400, detail="Interview is not active")
        
        # Get recent vision analysis (last 30 seconds)
        recent_time = datetime.utcnow()
        recent_responses = db.query(InterviewResponse).filter(
            InterviewResponse.interview_id == interview_id,
            InterviewResponse.vision_analysis.isnot(None),
            InterviewResponse.timestamp >= recent_time
        ).order_by(desc(InterviewResponse.timestamp)).limit(10).all()
        
        # Calculate real-time metrics
        real_time_metrics = {
            "interview_id": interview_id,
            "current_confidence": 0,
            "current_attention": 0,
            "current_emotion": "neutral",
            "eye_contact_level": 0,
            "gesture_activity": 0,
            "stress_level": 0,
            "engagement_score": 0
        }
        
        if recent_responses:
            # Calculate averages from recent frames
            confidences = []
            attentions = []
            emotions = []
            eye_contacts = []
            gestures = []
            stress_levels = []
            
            for response in recent_responses:
                try:
                    vision_data = json.loads(response.vision_analysis)
                    confidences.append(vision_data.get("confidence", 0))
                    attentions.append(vision_data.get("attention", 0))
                    emotions.append(vision_data.get("emotion", "neutral"))
                    eye_contacts.append(vision_data.get("eye_contact", 0))
                    gestures.append(len(vision_data.get("gestures", [])))
                    stress_levels.append(vision_data.get("stress_level", 0))
                except json.JSONDecodeError:
                    continue
            
            if confidences:
                real_time_metrics["current_confidence"] = sum(confidences) / len(confidences)
            if attentions:
                real_time_metrics["current_attention"] = sum(attentions) / len(attentions)
            if eye_contacts:
                real_time_metrics["eye_contact_level"] = sum(eye_contacts) / len(eye_contacts)
            if gestures:
                real_time_metrics["gesture_activity"] = sum(gestures) / len(gestures)
            if stress_levels:
                real_time_metrics["stress_level"] = sum(stress_levels) / len(stress_levels)
            
            # Calculate engagement score
            engagement_factors = [
                real_time_metrics["current_attention"],
                real_time_metrics["eye_contact_level"],
                1 - real_time_metrics["stress_level"]
            ]
            real_time_metrics["engagement_score"] = sum(engagement_factors) / len(engagement_factors)
            
            # Determine current emotion (most frequent in recent frames)
            if emotions:
                emotion_counts = {}
                for emotion in emotions:
                    emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
                real_time_metrics["current_emotion"] = max(emotion_counts, key=emotion_counts.get)
        
        return real_time_metrics
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get real-time metrics: {str(e)}")

@router.post("/detect-emotions")
async def detect_emotions(
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Detect emotions in a single image"""
    try:
        # Read and process the image
        image_data = await image.read()
        image_array = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        
        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image")
        
        # Detect emotions
        emotions_result = await interview_analyzer.detect_emotions(img)
        
        return {
            "emotions": emotions_result,
            "primary_emotion": max(emotions_result.items(), key=lambda x: x[1])[0] if emotions_result else "neutral"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to detect emotions: {str(e)}")

@router.post("/analyze-body-language")
async def analyze_body_language(
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Analyze body language and gestures"""
    try:
        # Read and process the image
        image_data = await image.read()
        image_array = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        
        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image")
        
        # Analyze body language
        body_language_result = await interview_analyzer.analyze_body_language(img)
        
        return {
            "body_language": body_language_result,
            "confidence": body_language_result.get("confidence", 0),
            "gestures": body_language_result.get("gestures", []),
            "posture": body_language_result.get("posture", "neutral")
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze body language: {str(e)}")

@router.get("/behavioral-summary/{interview_id}")
async def get_behavioral_summary(
    interview_id: int,
    db: Session = Depends(get_db)
):
    """Get a comprehensive behavioral summary for an interview"""
    try:
        # Verify interview exists
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Get all vision analysis data
        vision_responses = db.query(InterviewResponse).filter(
            InterviewResponse.interview_id == interview_id,
            InterviewResponse.vision_analysis.isnot(None)
        ).all()
        
        # Generate behavioral summary
        summary = await interview_analyzer.generate_behavioral_summary(vision_responses)
        
        return {
            "interview_id": interview_id,
            "behavioral_summary": summary,
            "total_analyzed_frames": len(vision_responses),
            "analysis_quality": "high" if len(vision_responses) > 50 else "medium"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get behavioral summary: {str(e)}") 