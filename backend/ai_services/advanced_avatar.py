import asyncio
import json
import logging
from typing import Dict, List, Optional, Tuple
import numpy as np
from datetime import datetime
import openai
from pydantic import BaseModel
import torch
import torch.nn as nn
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import librosa
import soundfile as sf
from gtts import gTTS
import pygame
import cv2
import mediapipe as mp
from PIL import Image, ImageDraw, ImageFont
import threading
import queue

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
    """Represents the avatar's response with multimodal features"""
    text: str
    emotion: AvatarEmotion
    voice_tone: str  # friendly, professional, encouraging, etc.
    facial_expression: str  # smile, neutral, concerned, etc.
    gesture: str  # nod, hand_gesture, lean_forward, etc.
    eye_contact: bool = True
    response_delay: float = 0.5  # seconds

class AdvancedAvatar:
    """
    Advanced AI Avatar with realistic human-like features:
    - Natural conversation flow
    - Emotional intelligence
    - Voice synthesis with emotion
    - Facial expressions and gestures
    - Eye contact and body language
    - Context awareness and memory
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.conversation_history = []
        self.candidate_profile = {}
        self.interview_context = {}
        self.emotional_state = AvatarEmotion()
        self.voice_queue = queue.Queue()
        self.visual_queue = queue.Queue()
        
        # Initialize AI models
        self._initialize_models()
        
        # Initialize voice and visual systems
        self._initialize_voice_system()
        self._initialize_visual_system()
        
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
    
    def _initialize_models(self):
        """Initialize AI models for conversation and emotion analysis"""
        try:
            # Initialize conversation model (using local LLM or OpenAI)
            if self.config.get('use_local_llm', False):
                self.conversation_model = self._load_local_llm()
            else:
                self.conversation_model = None  # Will use OpenAI API
            
            # Initialize emotion analysis model
            self.emotion_analyzer = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                return_all_scores=True
            )
            
            # Initialize sentiment analysis
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest"
            )
            
            logger.info("AI models initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing AI models: {e}")
            raise
    
    def _load_local_llm(self):
        """Load a local LLM for conversation generation"""
        try:
            # You can replace this with any local LLM like Llama, Mistral, etc.
            model_name = self.config.get('local_model_name', 'microsoft/DialoGPT-medium')
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForCausalLM.from_pretrained(model_name)
            
            # Add special tokens for conversation
            special_tokens = {
                'additional_special_tokens': [
                    '[AVATAR]', '[CANDIDATE]', '[INTERVIEW]', '[EMOTION]'
                ]
            }
            tokenizer.add_special_tokens(special_tokens)
            model.resize_token_embeddings(len(tokenizer))
            
            return {'tokenizer': tokenizer, 'model': model}
            
        except Exception as e:
            logger.error(f"Error loading local LLM: {e}")
            return None
    
    def _initialize_voice_system(self):
        """Initialize voice synthesis and processing"""
        try:
            # Initialize pygame for audio
            pygame.mixer.init()
            
            # Voice characteristics
            self.voice_characteristics = {
                'friendly': {'rate': 150, 'pitch': 1.1, 'volume': 0.8},
                'professional': {'rate': 130, 'pitch': 1.0, 'volume': 0.9},
                'empathetic': {'rate': 140, 'pitch': 0.95, 'volume': 0.85},
                'encouraging': {'rate': 145, 'pitch': 1.05, 'volume': 0.9}
            }
            
            logger.info("Voice system initialized")
            
        except Exception as e:
            logger.error(f"Error initializing voice system: {e}")
    
    def _initialize_visual_system(self):
        """Initialize visual avatar system"""
        try:
            # Initialize MediaPipe for face detection
            self.mp_face_detection = mp.solutions.face_detection
            self.mp_drawing = mp.solutions.drawing_utils
            self.face_detection = self.mp_face_detection.FaceDetection(
                model_selection=1, min_detection_confidence=0.5
            )
            
            # Avatar visual characteristics
            self.avatar_visuals = {
                'facial_expressions': {
                    'smile': {'mouth_curve': 0.8, 'eye_brightness': 1.2},
                    'neutral': {'mouth_curve': 0.0, 'eye_brightness': 1.0},
                    'concerned': {'mouth_curve': -0.3, 'eye_brightness': 0.8},
                    'encouraging': {'mouth_curve': 0.6, 'eye_brightness': 1.1}
                },
                'gestures': {
                    'nod': {'head_movement': 'vertical', 'intensity': 0.7},
                    'hand_gesture': {'hand_position': 'open', 'movement': 'smooth'},
                    'lean_forward': {'body_position': 'forward', 'intensity': 0.6}
                }
            }
            
            logger.info("Visual system initialized")
            
        except Exception as e:
            logger.error(f"Error initializing visual system: {e}")
    
    async def start_interview(self, candidate_info: Dict, job_info: Dict) -> AvatarResponse:
        """Start the interview with a personalized introduction"""
        self.candidate_profile = candidate_info
        self.interview_context = job_info
        self.current_phase = 'introduction'
        
        # Generate personalized introduction
        introduction = self._generate_introduction(candidate_info, job_info)
        
        # Update emotional state for introduction
        self.emotional_state.happiness = 0.7
        self.emotional_state.confidence = 0.9
        self.emotional_state.engagement = 0.8
        
        response = AvatarResponse(
            text=introduction,
            emotion=self.emotional_state,
            voice_tone='friendly',
            facial_expression='smile',
            gesture='nod',
            eye_contact=True,
            response_delay=1.0
        )
        
        # Add to conversation history
        self.conversation_history.append({
            'speaker': 'avatar',
            'text': introduction,
            'timestamp': datetime.now(),
            'phase': self.current_phase
        })
        
        return response
    
    def _generate_introduction(self, candidate_info: Dict, job_info: Dict) -> str:
        """Generate a personalized interview introduction"""
        name = candidate_info.get('name', 'there')
        position = job_info.get('title', 'this position')
        company = job_info.get('company', 'our company')
        
        introduction = f"""
        Hello {name}! Thank you for joining us today for the {position} position at {company}. 
        I'm your AI interviewer, and I'm excited to learn more about your background and experience.
        
        This interview will be about 15-20 minutes and will cover your technical skills, 
        work experience, and how you approach challenges. I'll also be happy to answer 
        any questions you have about the role.
        
        Let's start with you telling me a bit about yourself and what interests you about this position.
        """
        
        return introduction.strip()
    
    async def process_candidate_response(self, candidate_text: str, 
                                      candidate_emotion: Dict = None,
                                      candidate_confidence: float = None) -> AvatarResponse:
        """Process candidate's response and generate appropriate avatar response"""
        
        # Analyze candidate's response
        response_analysis = self._analyze_candidate_response(
            candidate_text, candidate_emotion, candidate_confidence
        )
        
        # Update conversation history
        self.conversation_history.append({
            'speaker': 'candidate',
            'text': candidate_text,
            'timestamp': datetime.now(),
            'phase': self.current_phase,
            'analysis': response_analysis
        })
        
        # Generate avatar response
        avatar_response = await self._generate_avatar_response(response_analysis)
        
        # Update emotional state based on interaction
        self._update_emotional_state(response_analysis)
        
        return avatar_response
    
    def _analyze_candidate_response(self, text: str, emotion: Dict = None, 
                                  confidence: float = None) -> Dict:
        """Analyze candidate's response for content, emotion, and engagement"""
        analysis = {
            'content_quality': 0.0,
            'relevance': 0.0,
            'engagement': 0.0,
            'confidence': confidence or 0.5,
            'emotion': emotion or {},
            'key_points': [],
            'follow_up_needed': False
        }
        
        try:
            # Analyze sentiment
            sentiment_result = self.sentiment_analyzer(text)[0]
            analysis['sentiment'] = sentiment_result
            
            # Analyze emotion
            emotion_result = self.emotion_analyzer(text)[0]
            analysis['emotion'] = emotion_result
            
            # Extract key points using NLP
            analysis['key_points'] = self._extract_key_points(text)
            
            # Assess content quality and relevance
            analysis['content_quality'] = self._assess_content_quality(text)
            analysis['relevance'] = self._assess_relevance(text)
            analysis['engagement'] = self._assess_engagement(text)
            
            # Determine if follow-up is needed
            analysis['follow_up_needed'] = self._needs_follow_up(text, analysis)
            
        except Exception as e:
            logger.error(f"Error analyzing candidate response: {e}")
        
        return analysis
    
    def _extract_key_points(self, text: str) -> List[str]:
        """Extract key points from candidate's response"""
        # Simple keyword extraction (can be enhanced with more sophisticated NLP)
        key_words = [
            'experience', 'skills', 'project', 'team', 'leadership',
            'technology', 'problem', 'solution', 'achievement', 'goal'
        ]
        
        points = []
        text_lower = text.lower()
        
        for word in key_words:
            if word in text_lower:
                # Extract sentence containing the keyword
                sentences = text.split('.')
                for sentence in sentences:
                    if word in sentence.lower():
                        points.append(sentence.strip())
                        break
        
        return points[:3]  # Limit to 3 key points
    
    def _assess_content_quality(self, text: str) -> float:
        """Assess the quality of candidate's response"""
        # Simple heuristics for content quality
        score = 0.5  # Base score
        
        # Length factor
        word_count = len(text.split())
        if 20 <= word_count <= 100:
            score += 0.2
        elif word_count > 100:
            score += 0.1
        
        # Specificity factor
        specific_indicators = ['because', 'specifically', 'for example', 'in my experience']
        for indicator in specific_indicators:
            if indicator in text.lower():
                score += 0.1
        
        # Structure factor
        if any(word in text.lower() for word in ['first', 'second', 'finally', 'then']):
            score += 0.1
        
        return min(score, 1.0)
    
    def _assess_relevance(self, text: str) -> float:
        """Assess relevance to current interview phase"""
        phase_keywords = {
            'introduction': ['background', 'experience', 'interest', 'career'],
            'technical_assessment': ['technical', 'skills', 'technology', 'project', 'problem'],
            'behavioral_assessment': ['team', 'challenge', 'situation', 'approach', 'stress'],
            'closing': ['question', 'salary', 'start', 'availability']
        }
        
        current_keywords = phase_keywords.get(self.current_phase, [])
        text_lower = text.lower()
        
        relevant_words = sum(1 for keyword in current_keywords if keyword in text_lower)
        return min(relevant_words / len(current_keywords), 1.0)
    
    def _assess_engagement(self, text: str) -> float:
        """Assess candidate's engagement level"""
        engagement_indicators = [
            'excited', 'passionate', 'interested', 'motivated', 'enthusiastic',
            'love', 'enjoy', 'fascinated', 'curious', 'eager'
        ]
        
        text_lower = text.lower()
        engagement_count = sum(1 for indicator in engagement_indicators if indicator in text_lower)
        
        return min(engagement_count * 0.2, 1.0)
    
    def _needs_follow_up(self, text: str, analysis: Dict) -> bool:
        """Determine if follow-up questions are needed"""
        # Check if response is too short
        if len(text.split()) < 15:
            return True
        
        # Check if response lacks specific examples
        if analysis['content_quality'] < 0.6:
            return True
        
        # Check if response is not relevant
        if analysis['relevance'] < 0.5:
            return True
        
        return False
    
    async def _generate_avatar_response(self, analysis: Dict) -> AvatarResponse:
        """Generate avatar's response based on candidate's response analysis"""
        
        # Determine response type
        if analysis['follow_up_needed']:
            response_type = 'follow_up'
        elif analysis['content_quality'] > 0.8:
            response_type = 'positive_feedback'
        else:
            response_type = 'next_question'
        
        # Generate response text
        response_text = self._generate_response_text(response_type, analysis)
        
        # Determine emotional state and visual cues
        emotion, voice_tone, facial_expression, gesture = self._determine_avatar_cues(
            response_type, analysis
        )
        
        # Update conversation history
        self.conversation_history.append({
            'speaker': 'avatar',
            'text': response_text,
            'timestamp': datetime.now(),
            'phase': self.current_phase,
            'response_type': response_type
        })
        
        return AvatarResponse(
            text=response_text,
            emotion=emotion,
            voice_tone=voice_tone,
            facial_expression=facial_expression,
            gesture=gesture,
            eye_contact=True,
            response_delay=0.8
        )
    
    def _generate_response_text(self, response_type: str, analysis: Dict) -> str:
        """Generate appropriate response text"""
        
        if response_type == 'follow_up':
            return self._generate_follow_up_question(analysis)
        elif response_type == 'positive_feedback':
            return self._generate_positive_feedback(analysis)
        else:
            return self._generate_next_question()
    
    def _generate_follow_up_question(self, analysis: Dict) -> str:
        """Generate follow-up questions to get more specific information"""
        follow_up_templates = [
            "That's interesting! Could you give me a specific example of that?",
            "I'd love to hear more details about that experience. What was the outcome?",
            "That sounds promising. How did you approach that situation?",
            "Could you elaborate on that? What were the key challenges you faced?"
        ]
        
        return np.random.choice(follow_up_templates)
    
    def _generate_positive_feedback(self, analysis: Dict) -> str:
        """Generate positive feedback for good responses"""
        feedback_templates = [
            "That's excellent! Your experience aligns well with what we're looking for.",
            "Thank you for sharing that. It shows strong problem-solving skills.",
            "That's a great example. I can see how your background would be valuable here.",
            "I appreciate your detailed response. It gives me a clear picture of your capabilities."
        ]
        
        return np.random.choice(feedback_templates)
    
    def _generate_next_question(self) -> str:
        """Generate the next question based on interview phase"""
        current_phase = self.interview_phases[self.current_phase]
        questions = current_phase['questions']
        
        # Simple question selection (can be enhanced with more logic)
        return np.random.choice(questions)
    
    def _determine_avatar_cues(self, response_type: str, analysis: Dict) -> Tuple[AvatarEmotion, str, str, str]:
        """Determine avatar's emotional state and visual/audio cues"""
        
        if response_type == 'positive_feedback':
            emotion = AvatarEmotion(
                happiness=0.8,
                confidence=0.9,
                engagement=0.9,
                empathy=0.8,
                professionalism=0.9
            )
            return emotion, 'encouraging', 'smile', 'nod'
        
        elif response_type == 'follow_up':
            emotion = AvatarEmotion(
                happiness=0.6,
                confidence=0.8,
                engagement=0.9,
                empathy=0.9,
                professionalism=0.8
            )
            return emotion, 'empathetic', 'concerned', 'lean_forward'
        
        else:  # next_question
            emotion = AvatarEmotion(
                happiness=0.7,
                confidence=0.9,
                engagement=0.8,
                empathy=0.7,
                professionalism=0.9
            )
            return emotion, 'professional', 'neutral', 'hand_gesture'
    
    def _update_emotional_state(self, analysis: Dict):
        """Update avatar's emotional state based on interaction"""
        # Adjust emotional state based on candidate's response quality
        if analysis['content_quality'] > 0.7:
            self.emotional_state.happiness += 0.1
            self.emotional_state.engagement += 0.1
        else:
            self.emotional_state.happiness -= 0.05
            self.emotional_state.engagement += 0.05  # Still engaged to help
        
        # Clamp values between 0 and 1
        for field in self.emotional_state.__fields__:
            value = getattr(self.emotional_state, field)
            setattr(self.emotional_state, field, max(0.0, min(1.0, value)))
    
    async def synthesize_voice(self, text: str, voice_tone: str) -> str:
        """Synthesize voice for the avatar's response"""
        try:
            # Get voice characteristics for the tone
            characteristics = self.voice_characteristics.get(voice_tone, self.voice_characteristics['professional'])
            
            # Generate speech using gTTS
            tts = gTTS(text=text, lang='en', slow=False)
            
            # Save to temporary file
            audio_file = f"temp_audio_{datetime.now().timestamp()}.mp3"
            tts.save(audio_file)
            
            # Process audio with characteristics
            processed_audio = self._process_audio(audio_file, characteristics)
            
            return processed_audio
            
        except Exception as e:
            logger.error(f"Error synthesizing voice: {e}")
            return None
    
    def _process_audio(self, audio_file: str, characteristics: Dict) -> str:
        """Process audio with specific characteristics"""
        try:
            # Load audio
            y, sr = librosa.load(audio_file)
            
            # Apply rate changes
            if characteristics['rate'] != 150:  # Default rate
                rate_factor = characteristics['rate'] / 150
                y = librosa.effects.time_stretch(y, rate=rate_factor)
            
            # Apply pitch changes
            if characteristics['pitch'] != 1.0:
                y = librosa.effects.pitch_shift(y, sr=sr, n_steps=characteristics['pitch'] - 1)
            
            # Save processed audio
            processed_file = audio_file.replace('.mp3', '_processed.wav')
            sf.write(processed_file, y, sr)
            
            return processed_file
            
        except Exception as e:
            logger.error(f"Error processing audio: {e}")
            return audio_file
    
    def get_interview_summary(self) -> Dict:
        """Get a summary of the interview session"""
        return {
            'total_questions': len([msg for msg in self.conversation_history if msg['speaker'] == 'avatar']),
            'candidate_responses': len([msg for msg in self.conversation_history if msg['speaker'] == 'candidate']),
            'phases_completed': list(set(msg['phase'] for msg in self.conversation_history)),
            'average_response_quality': np.mean([
                msg.get('analysis', {}).get('content_quality', 0.5) 
                for msg in self.conversation_history 
                if msg['speaker'] == 'candidate'
            ]),
            'emotional_progression': self._get_emotional_progression(),
            'key_insights': self._extract_key_insights()
        }
    
    def _get_emotional_progression(self) -> List[Dict]:
        """Get the progression of emotional states throughout the interview"""
        # This would track emotional state changes over time
        return [
            {'timestamp': msg['timestamp'], 'emotion': self.emotional_state.dict()}
            for msg in self.conversation_history
            if msg['speaker'] == 'avatar'
        ]
    
    def _extract_key_insights(self) -> List[str]:
        """Extract key insights from the interview"""
        insights = []
        
        # Analyze response patterns
        candidate_responses = [msg for msg in self.conversation_history if msg['speaker'] == 'candidate']
        
        if candidate_responses:
            avg_quality = np.mean([
                resp.get('analysis', {}).get('content_quality', 0.5) 
                for resp in candidate_responses
            ])
            
            if avg_quality > 0.8:
                insights.append("Candidate provided detailed, high-quality responses")
            elif avg_quality < 0.6:
                insights.append("Candidate responses were brief and lacked detail")
            
            # Analyze engagement
            avg_engagement = np.mean([
                resp.get('analysis', {}).get('engagement', 0.5) 
                for resp in candidate_responses
            ])
            
            if avg_engagement > 0.7:
                insights.append("Candidate showed high engagement throughout")
            elif avg_engagement < 0.4:
                insights.append("Candidate appeared disengaged")
        
        return insights 