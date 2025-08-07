from fastapi import APIRouter, HTTPException, Depends, Form, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional, Dict, List
import json
import logging
from datetime import datetime

from database.database import get_db
from ai_services.conscious_avatar_simple import ConsciousAvatar
from database.models import Interview, Candidate, Job

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/conscious-avatar", tags=["Conscious Avatar"])

# Initialize conscious avatar
conscious_avatar = ConsciousAvatar()

@router.post("/initialize")
async def initialize_conscious_avatar():
    """Initialize the conscious avatar system"""
    try:
        # Initialize the conscious avatar
        status = conscious_avatar.get_consciousness_status()
        
        return {
            "message": "Conscious avatar initialized successfully",
            "status": status,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error initializing conscious avatar: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to initialize conscious avatar: {str(e)}")

@router.post("/interact")
async def interact_with_avatar(
    message: str = Form(...),
    context: Optional[str] = Form(None),
    interview_id: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    """Interact with the conscious avatar"""
    try:
        # Prepare input data
        input_data = {
            "text": message,
            "context": context,
            "interview_id": interview_id,
            "timestamp": datetime.now().isoformat()
        }
        
        # Process interaction with conscious avatar
        response = conscious_avatar.process_interaction(input_data)
        
        # Save interaction to database if interview_id is provided
        if interview_id:
            interview = db.query(Interview).filter(Interview.id == interview_id).first()
            if interview:
                # Create interview response record
                interview_response = InterviewResponse(
                    interview_id=interview_id,
                    response_text=message,
                    ai_response=response.get('response', ''),
                    ai_analysis=json.dumps(response),
                    timestamp=datetime.utcnow()
                )
                db.add(interview_response)
                db.commit()
        
        return {
            "response": response.get('response', ''),
            "emotional_state": response.get('emotional_state', {}),
            "patterns_detected": response.get('patterns_detected', []),
            "learning_value": response.get('learning_value', 0.0),
            "consciousness_level": response.get('consciousness_level', 'conscious'),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error in avatar interaction: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to process interaction: {str(e)}")

@router.get("/status")
async def get_avatar_status():
    """Get the current status of the conscious avatar"""
    try:
        status = conscious_avatar.get_consciousness_status()
        
        return {
            "status": status,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting avatar status: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get avatar status: {str(e)}")

@router.post("/learn")
async def trigger_learning(
    learning_data: Dict,
    learning_type: str = Form("interaction"),
    priority: str = Form("normal")
):
    """Trigger a learning process for the conscious avatar"""
    try:
        # Create learning experience
        from backend.ai_services.conscious_avatar import LearningExperience
        
        learning_experience = LearningExperience(
            scenario=learning_type,
            input_data=learning_data,
            response=learning_data.get('response', ''),
            outcome=learning_data.get('outcome', 'pending'),
            feedback=learning_data.get('feedback', ''),
            learning_value=learning_data.get('learning_value', 0.5),
            timestamp=datetime.now(),
            patterns_identified=learning_data.get('patterns', [])
        )
        
        # Add to learning queue
        conscious_avatar._add_to_learning_queue(learning_experience)
        
        return {
            "message": "Learning experience queued successfully",
            "learning_type": learning_type,
            "priority": priority,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error triggering learning: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to trigger learning: {str(e)}")

@router.post("/knowledge")
async def add_knowledge(
    topic: str = Form(...),
    content: str = Form(...),
    source: str = Form(...),
    confidence: float = Form(0.5),
    related_topics: Optional[str] = Form(None),
    applications: Optional[str] = Form(None)
):
    """Add new knowledge to the conscious avatar"""
    try:
        from backend.ai_services.conscious_avatar import KnowledgeChunk
        
        # Parse related topics and applications
        related_topics_list = json.loads(related_topics) if related_topics else []
        applications_list = json.loads(applications) if applications else []
        
        # Create knowledge chunk
        knowledge = KnowledgeChunk(
            topic=topic,
            content=content,
            source=source,
            confidence=confidence,
            timestamp=datetime.now(),
            related_topics=related_topics_list,
            applications=applications_list
        )
        
        # Add to knowledge queue
        conscious_avatar._add_knowledge_to_memory(knowledge)
        conscious_avatar.knowledge_base[topic] = knowledge
        
        return {
            "message": "Knowledge added successfully",
            "topic": topic,
            "confidence": confidence,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error adding knowledge: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to add knowledge: {str(e)}")

@router.get("/knowledge")
async def get_knowledge_base():
    """Get the current knowledge base of the conscious avatar"""
    try:
        knowledge_base = {}
        
        for topic, knowledge in conscious_avatar.knowledge_base.items():
            knowledge_base[topic] = {
                "content": knowledge.content,
                "source": knowledge.source,
                "confidence": knowledge.confidence,
                "timestamp": knowledge.timestamp.isoformat(),
                "related_topics": knowledge.related_topics,
                "applications": knowledge.applications
            }
        
        return {
            "knowledge_base": knowledge_base,
            "total_knowledge_chunks": len(knowledge_base),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting knowledge base: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get knowledge base: {str(e)}")

@router.get("/learning-history")
async def get_learning_history():
    """Get the learning history of the conscious avatar"""
    try:
        learning_history = []
        
        for experience in conscious_avatar.learning_history:
            learning_history.append({
                "scenario": experience.scenario,
                "input_data": experience.input_data,
                "response": experience.response,
                "outcome": experience.outcome,
                "feedback": experience.feedback,
                "learning_value": experience.learning_value,
                "timestamp": experience.timestamp.isoformat(),
                "patterns_identified": experience.patterns_identified
            })
        
        return {
            "learning_history": learning_history,
            "total_experiences": len(learning_history),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting learning history: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get learning history: {str(e)}")

@router.post("/save-state")
async def save_consciousness_state():
    """Save the current consciousness state"""
    try:
        filepath = f"models/consciousness_state_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        # Ensure models directory exists
        import os
        os.makedirs("models", exist_ok=True)
        
        conscious_avatar.save_consciousness_state(filepath)
        
        return {
            "message": "Consciousness state saved successfully",
            "filepath": filepath,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error saving consciousness state: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save consciousness state: {str(e)}")

@router.post("/load-state")
async def load_consciousness_state(filepath: str = Form(...)):
    """Load consciousness state from file"""
    try:
        conscious_avatar.load_consciousness_state(filepath)
        
        return {
            "message": "Consciousness state loaded successfully",
            "filepath": filepath,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error loading consciousness state: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to load consciousness state: {str(e)}")

@router.post("/enhance-consciousness")
async def enhance_consciousness():
    """Trigger consciousness enhancement process"""
    try:
        # Get current status
        current_status = conscious_avatar.get_consciousness_status()
        
        # Enhance emotional intelligence
        conscious_avatar.emotional_state['empathy'] = min(1.0, conscious_avatar.emotional_state['empathy'] + 0.1)
        conscious_avatar.emotional_state['curiosity'] = min(1.0, conscious_avatar.emotional_state['curiosity'] + 0.1)
        
        # Enhance personality traits
        conscious_avatar.personality_traits['openness'] = min(1.0, conscious_avatar.personality_traits['openness'] + 0.05)
        conscious_avatar.personality_traits['creativity'] = min(1.0, conscious_avatar.personality_traits['creativity'] + 0.05)
        
        # Get enhanced status
        enhanced_status = conscious_avatar.get_consciousness_status()
        
        return {
            "message": "Consciousness enhanced successfully",
            "previous_status": current_status,
            "enhanced_status": enhanced_status,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error enhancing consciousness: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to enhance consciousness: {str(e)}")

@router.get("/introspection")
async def get_introspection_log():
    """Get the introspection log of the conscious avatar"""
    try:
        introspection_log = []
        
        for introspection in conscious_avatar.introspection_log:
            introspection_log.append({
                "timestamp": introspection['timestamp'].isoformat(),
                "consciousness_level": introspection['consciousness_level'],
                "emotional_state": introspection['emotional_state'],
                "learning_progress": introspection['learning_progress'],
                "knowledge_base_size": introspection['knowledge_base_size'],
                "memory_network_size": introspection['memory_network_size'],
                "consciousness_stream_length": introspection['consciousness_stream_length']
            })
        
        return {
            "introspection_log": introspection_log,
            "total_entries": len(introspection_log),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting introspection log: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get introspection log: {str(e)}")

@router.post("/interview-integration")
async def integrate_with_interview(
    interview_id: int = Form(...),
    interaction_type: str = Form("question_response"),
    db: Session = Depends(get_db)
):
    """Integrate conscious avatar with interview system"""
    try:
        # Get interview details
        interview = db.query(Interview).filter(Interview.id == interview_id).first()
        if not interview:
            raise HTTPException(status_code=404, detail="Interview not found")
        
        # Get candidate and job details
        candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
        job = db.query(Job).filter(Job.id == interview.job_id).first()
        
        # Create context for conscious avatar
        context = {
            "interview_id": interview_id,
            "candidate_name": candidate.name if candidate else "Unknown",
            "job_title": job.title if job else "Unknown",
            "interview_type": interview.interview_type,
            "interaction_type": interaction_type
        }
        
        # Process with conscious avatar
        input_data = {
            "text": f"Interview context: {context}",
            "context": json.dumps(context),
            "interview_id": interview_id
        }
        
        response = conscious_avatar.process_interaction(input_data)
        
        return {
            "message": "Interview integration successful",
            "interview_id": interview_id,
            "conscious_avatar_response": response,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error integrating with interview: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to integrate with interview: {str(e)}")

@router.get("/consciousness-evolution")
async def get_consciousness_evolution():
    """Get the evolution of consciousness over time"""
    try:
        evolution_data = []
        
        # Analyze consciousness stream for evolution
        for event in conscious_avatar.consciousness_stream:
            if event['event_type'] in ['interaction_received', 'response_generated']:
                evolution_data.append({
                    "timestamp": event['timestamp'].isoformat(),
                    "consciousness_level": event['consciousness_level'],
                    "event_type": event['event_type']
                })
        
        return {
            "consciousness_evolution": evolution_data,
            "total_events": len(evolution_data),
            "current_consciousness_level": conscious_avatar.consciousness_level.value,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting consciousness evolution: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get consciousness evolution: {str(e)}") 