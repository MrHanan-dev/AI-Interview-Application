import asyncio
import json
import logging
from typing import Dict, List, Optional, Tuple
import numpy as np
from datetime import datetime
import openai
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AvatarEmotion(BaseModel):
    """Represents the avatar's emotional state"""
    happiness: float = 0.5  # 0-1
    confidence: float = 0.5  # 0-1
    engagement: float = 0.5  # 0-1
    empathy: float = 0.5  # 0-1
    professionalism: float = 0.8  # 0-1

class AvatarResponse(BaseModel):
    """Represents the avatar's response with basic features"""
    text: str
    emotion: AvatarEmotion
    voice_tone: str  # friendly, professional, encouraging, etc.
    facial_expression: str  # smile, neutral, concerned, etc.
    gesture: str  # nod, hand_gesture, lean_forward, etc.
    eye_contact: bool = True
    response_delay: float = 0.5  # seconds

class AdvancedAvatar:
    """
    Simplified Advanced AI Avatar with core features:
    - Natural conversation flow
    - Emotional intelligence
    - Context awareness and memory
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.conversation_history = []
        self.candidate_profile = {}
        self.interview_context = {}
        self.emotional_state = AvatarEmotion()
        
        # Interview phases and questions
        self.interview_phases = {
            'introduction': {
                'duration': 120,  # seconds
                'questions': [
                    "Tell me about yourself and your background.",
                    "What interests you about this position?",
                    "What are your career goals?"
                ],
                'tone': 'friendly',
                'engagement_level': 0.8
            },
            'technical_assessment': {
                'duration': 300,
                'questions': [
                    "Can you walk me through your technical experience?",
                    "How do you approach problem-solving?",
                    "Describe a challenging project you worked on."
                ],
                'tone': 'professional',
                'engagement_level': 0.9
            },
            'behavioral_assessment': {
                'duration': 240,
                'questions': [
                    "Tell me about a time you worked in a team.",
                    "How do you handle stress and pressure?",
                    "What's your approach to learning new technologies?"
                ],
                'tone': 'empathetic',
                'engagement_level': 0.85
            },
            'closing': {
                'duration': 60,
                'questions': [
                    "Do you have any questions for me?",
                    "What are your salary expectations?",
                    "When would you be available to start?"
                ],
                'tone': 'professional',
                'engagement_level': 0.7
            }
        }
        
        self.current_phase = 'introduction'
        self.current_question_index = 0
        
    async def start_interview(self, candidate_info: Dict, job_info: Dict) -> AvatarResponse:
        """Start the interview session"""
        self.candidate_profile = candidate_info
        self.interview_context = job_info
        self.current_phase = 'introduction'
        self.current_question_index = 0
        
        introduction_text = self._generate_introduction(candidate_info, job_info)
        
        # Set emotional state for introduction
        self.emotional_state.happiness = 0.7
        self.emotional_state.confidence = 0.8
        self.emotional_state.engagement = 0.8
        self.emotional_state.empathy = 0.6
        self.emotional_state.professionalism = 0.9
        
        return AvatarResponse(
            text=introduction_text,
            emotion=self.emotional_state,
            voice_tone='friendly',
            facial_expression='smile',
            gesture='nod',
            eye_contact=True,
            response_delay=1.0
        )
    
    def _generate_introduction(self, candidate_info: Dict, job_info: Dict) -> str:
        """Generate interview introduction"""
        candidate_name = candidate_info.get('name', 'there')
        job_title = job_info.get('title', 'this position')
        company_name = job_info.get('company', 'our company')
        
        introduction = f"""
Hello {candidate_name}! Welcome to your interview for the {job_title} position at {company_name}. 
I'm your AI interviewer today, and I'm excited to learn more about your background and experience.

Let's start with a few questions to get to know you better. Please feel free to be yourself and share your thoughts openly.

{self.interview_phases['introduction']['questions'][0]}
        """.strip()
        
        return introduction
    
    async def process_candidate_response(self, candidate_text: str, 
                                      candidate_emotion: Dict = None,
                                      candidate_confidence: float = None) -> AvatarResponse:
        """Process candidate's response and generate avatar response"""
        
        # Add to conversation history
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'speaker': 'candidate',
            'text': candidate_text,
            'emotion': candidate_emotion,
            'confidence': candidate_confidence
        })
        
        # Analyze the response
        analysis = self._analyze_candidate_response(candidate_text, candidate_emotion, candidate_confidence)
        
        # Generate avatar response
        avatar_response = await self._generate_avatar_response(analysis)
        
        # Add avatar response to history
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'speaker': 'avatar',
            'text': avatar_response.text,
            'emotion': avatar_response.emotion.dict(),
            'response_type': 'follow_up' if '?' in avatar_response.text else 'feedback'
        })
        
        return avatar_response
    
    def _analyze_candidate_response(self, text: str, emotion: Dict = None, 
                                  confidence: float = None) -> Dict:
        """Analyze candidate's response"""
        
        # Basic text analysis
        word_count = len(text.split())
        sentence_count = len([s for s in text.split('.') if s.strip()])
        
        # Extract key points (simplified)
        key_points = self._extract_key_points(text)
        
        # Assess quality metrics
        content_quality = self._assess_content_quality(text)
        relevance = self._assess_relevance(text)
        engagement = self._assess_engagement(text)
        
        analysis = {
            'text_length': word_count,
            'sentence_count': sentence_count,
            'key_points': key_points,
            'content_quality': content_quality,
            'relevance': relevance,
            'engagement': engagement,
            'candidate_emotion': emotion,
            'candidate_confidence': confidence,
            'needs_follow_up': self._needs_follow_up(text, {
                'content_quality': content_quality,
                'relevance': relevance,
                'engagement': engagement
            })
        }
        
        return analysis
    
    def _extract_key_points(self, text: str) -> List[str]:
        """Extract key points from text (simplified)"""
        # Simple keyword extraction
        keywords = ['experience', 'project', 'team', 'technology', 'problem', 'solution', 'goal', 'skill']
        found_keywords = [word for word in keywords if word.lower() in text.lower()]
        return found_keywords[:3]  # Return top 3
    
    def _assess_content_quality(self, text: str) -> float:
        """Assess the quality of the response content"""
        if len(text) < 10:
            return 0.3
        elif len(text) < 50:
            return 0.6
        elif len(text) < 200:
            return 0.8
        else:
            return 0.9
    
    def _assess_relevance(self, text: str) -> float:
        """Assess relevance to the current question"""
        # Simple relevance check based on keywords
        relevant_keywords = ['experience', 'background', 'position', 'career', 'goal']
        found_relevant = sum(1 for word in relevant_keywords if word.lower() in text.lower())
        return min(1.0, found_relevant / len(relevant_keywords))
    
    def _assess_engagement(self, text: str) -> float:
        """Assess engagement level"""
        # Simple engagement assessment
        if len(text) < 20:
            return 0.4
        elif len(text) < 100:
            return 0.7
        else:
            return 0.9
    
    def _needs_follow_up(self, text: str, analysis: Dict) -> bool:
        """Determine if follow-up question is needed"""
        return (analysis['content_quality'] < 0.6 or 
                analysis['relevance'] < 0.5 or 
                analysis['engagement'] < 0.5)
    
    async def _generate_avatar_response(self, analysis: Dict) -> AvatarResponse:
        """Generate avatar response based on analysis"""
        
        if analysis['needs_follow_up']:
            response_text = self._generate_follow_up_question(analysis)
            response_type = 'follow_up'
        else:
            response_text = self._generate_positive_feedback(analysis)
            response_type = 'feedback'
        
        # Determine avatar cues
        emotion, voice_tone, facial_expression, gesture = self._determine_avatar_cues(response_type, analysis)
        
        # Update emotional state
        self._update_emotional_state(analysis)
        
        return AvatarResponse(
            text=response_text,
            emotion=emotion,
            voice_tone=voice_tone,
            facial_expression=facial_expression,
            gesture=gesture,
            eye_contact=True,
            response_delay=0.8
        )
    
    def _generate_follow_up_question(self, analysis: Dict) -> str:
        """Generate follow-up question"""
        follow_ups = [
            "Could you elaborate on that?",
            "Can you provide a specific example?",
            "What was the outcome of that situation?",
            "How did you handle that challenge?",
            "What did you learn from that experience?"
        ]
        
        # Choose based on analysis
        if analysis['content_quality'] < 0.6:
            return "Could you provide more details about your experience?"
        elif analysis['relevance'] < 0.5:
            return "How does that relate to the position you're applying for?"
        else:
            return "Could you elaborate on that?"
    
    def _generate_positive_feedback(self, analysis: Dict) -> str:
        """Generate positive feedback"""
        feedbacks = [
            "That's very interesting. Thank you for sharing that.",
            "I appreciate your detailed response.",
            "That's a great example. Thank you.",
            "Excellent point. I can see your experience clearly.",
            "Thank you for that comprehensive answer."
        ]
        
        # Choose based on quality
        if analysis['content_quality'] > 0.8:
            return "Excellent response! That's very comprehensive and relevant."
        else:
            return "Thank you for sharing that with me."
    
    def _determine_avatar_cues(self, response_type: str, analysis: Dict) -> Tuple[AvatarEmotion, str, str, str]:
        """Determine avatar emotional cues"""
        
        if response_type == 'follow_up':
            emotion = AvatarEmotion(
                happiness=0.6,
                confidence=0.8,
                engagement=0.9,
                empathy=0.7,
                professionalism=0.9
            )
            voice_tone = 'encouraging'
            facial_expression = 'attentive'
            gesture = 'lean_forward'
        else:
            emotion = AvatarEmotion(
                happiness=0.8,
                confidence=0.9,
                engagement=0.8,
                empathy=0.8,
                professionalism=0.9
            )
            voice_tone = 'positive'
            facial_expression = 'smile'
            gesture = 'nod'
        
        return emotion, voice_tone, facial_expression, gesture
    
    def _update_emotional_state(self, analysis: Dict):
        """Update avatar's emotional state based on candidate response"""
        # Simple emotional state update
        if analysis['engagement'] > 0.7:
            self.emotional_state.happiness += 0.1
        if analysis['content_quality'] > 0.8:
            self.emotional_state.confidence += 0.05
        
        # Keep values in bounds
        self.emotional_state.happiness = min(1.0, max(0.0, self.emotional_state.happiness))
        self.emotional_state.confidence = min(1.0, max(0.0, self.emotional_state.confidence))
    
    def get_interview_summary(self) -> Dict:
        """Get interview summary"""
        return {
            'total_responses': len(self.conversation_history),
            'candidate_responses': len([r for r in self.conversation_history if r['speaker'] == 'candidate']),
            'avatar_responses': len([r for r in self.conversation_history if r['speaker'] == 'avatar']),
            'current_phase': self.current_phase,
            'emotional_progression': self._get_emotional_progression(),
            'key_insights': self._extract_key_insights()
        }
    
    def _get_emotional_progression(self) -> List[Dict]:
        """Get emotional progression throughout interview"""
        return [
            {
                'phase': self.current_phase,
                'happiness': self.emotional_state.happiness,
                'confidence': self.emotional_state.confidence,
                'engagement': self.emotional_state.engagement
            }
        ]
    
    def _extract_key_insights(self) -> List[str]:
        """Extract key insights from the interview"""
        insights = []
        for response in self.conversation_history:
            if response['speaker'] == 'candidate' and len(response['text']) > 50:
                insights.append(f"Candidate shared: {response['text'][:100]}...")
        return insights[:5]  # Return top 5 insights 