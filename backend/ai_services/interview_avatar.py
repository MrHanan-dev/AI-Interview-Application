import openai
import json
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import asyncio
from dataclasses import dataclass
from enum import Enum
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class InterviewPhase(Enum):
    INTRODUCTION = "introduction"
    TECHNICAL_QUESTIONS = "technical_questions"
    BEHAVIORAL_QUESTIONS = "behavioral_questions"
    PROBLEM_SOLVING = "problem_solving"
    CLOSING = "closing"

@dataclass
class InterviewContext:
    job_title: str
    required_skills: List[str]
    experience_level: str
    candidate_name: str
    candidate_background: Dict
    current_phase: InterviewPhase
    questions_asked: List[str]
    responses_received: List[str]
    time_elapsed: float
    confidence_score: float
    confusion_detected: bool

@dataclass
class AvatarResponse:
    text: str
    emotion: str
    gesture: str
    follow_up_question: Optional[str]
    phase_transition: Optional[InterviewPhase]

class InterviewAvatar:
    def __init__(self, openai_api_key: str, avatar_name: str = "Sarah"):
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        self.avatar_name = avatar_name
        self.interview_context = None
        
        # Predefined question banks
        self.technical_questions = {
            "python": [
                "Can you explain the difference between a list and a tuple in Python?",
                "How would you handle memory management in a large-scale Python application?",
                "What are decorators and how would you use them?",
                "Explain the concept of generators in Python.",
                "How would you implement a singleton pattern in Python?"
            ],
            "javascript": [
                "Explain the difference between var, let, and const in JavaScript.",
                "How does the event loop work in JavaScript?",
                "What are closures and how do you use them?",
                "Explain the concept of promises and async/await.",
                "How would you handle cross-browser compatibility issues?"
            ],
            "machine_learning": [
                "Can you explain the difference between supervised and unsupervised learning?",
                "How would you handle overfitting in a machine learning model?",
                "Explain the concept of cross-validation.",
                "What are the trade-offs between different algorithms?",
                "How would you approach feature engineering for a new dataset?"
            ],
            "data_science": [
                "How would you clean and preprocess a messy dataset?",
                "Explain the concept of statistical significance.",
                "How would you handle missing data in a dataset?",
                "What visualization techniques would you use for different types of data?",
                "How would you approach A/B testing for a new feature?"
            ]
        }
        
        self.behavioral_questions = [
            "Tell me about a challenging project you worked on and how you overcame obstacles.",
            "Describe a time when you had to work with a difficult team member.",
            "How do you handle tight deadlines and pressure?",
            "Tell me about a time when you had to learn a new technology quickly.",
            "Describe a situation where you had to make a difficult decision.",
            "How do you stay updated with the latest industry trends?",
            "Tell me about a time when you had to explain a complex concept to a non-technical person.",
            "Describe a situation where you had to take initiative without being asked."
        ]
        
        self.problem_solving_questions = [
            "How would you design a scalable web application?",
            "Design a system to handle millions of concurrent users.",
            "How would you optimize a slow database query?",
            "Design a recommendation system for an e-commerce platform.",
            "How would you implement real-time chat functionality?",
            "Design a system to detect and prevent fraud in financial transactions."
        ]
        
        logger.info(f"Interview Avatar '{avatar_name}' initialized successfully")
    
    def start_interview(self, job_title: str, required_skills: List[str], 
                       experience_level: str, candidate_name: str, 
                       candidate_background: Dict) -> AvatarResponse:
        """Start a new interview session"""
        self.interview_context = InterviewContext(
            job_title=job_title,
            required_skills=required_skills,
            experience_level=experience_level,
            candidate_name=candidate_name,
            candidate_background=candidate_background,
            current_phase=InterviewPhase.INTRODUCTION,
            questions_asked=[],
            responses_received=[],
            time_elapsed=0.0,
            confidence_score=0.5,
            confusion_detected=False
        )
        
        introduction = self._generate_introduction()
        return AvatarResponse(
            text=introduction,
            emotion="friendly",
            gesture="wave",
            follow_up_question=None,
            phase_transition=InterviewPhase.TECHNICAL_QUESTIONS
        )
    
    def process_candidate_response(self, response: str, 
                                 confidence_score: float = 0.5,
                                 confusion_detected: bool = False) -> AvatarResponse:
        """Process candidate's response and generate appropriate follow-up"""
        if not self.interview_context:
            raise ValueError("No active interview session")
        
        # Update context
        self.interview_context.responses_received.append(response)
        self.interview_context.confidence_score = confidence_score
        self.interview_context.confusion_detected = confusion_detected
        
        # Generate appropriate response based on current phase and candidate's response
        avatar_response = self._generate_contextual_response(response)
        
        return avatar_response
    
    def generate_question(self, phase: InterviewPhase = None) -> AvatarResponse:
        """Generate the next question based on the current phase"""
        if not self.interview_context:
            raise ValueError("No active interview session")
        
        current_phase = phase or self.interview_context.current_phase
        
        if current_phase == InterviewPhase.TECHNICAL_QUESTIONS:
            question = self._generate_technical_question()
        elif current_phase == InterviewPhase.BEHAVIORAL_QUESTIONS:
            question = self._generate_behavioral_question()
        elif current_phase == InterviewPhase.PROBLEM_SOLVING:
            question = self._generate_problem_solving_question()
        else:
            question = self._generate_closing_statement()
        
        self.interview_context.questions_asked.append(question)
        
        return AvatarResponse(
            text=question,
            emotion="professional",
            gesture="point",
            follow_up_question=None,
            phase_transition=None
        )
    
    def _generate_introduction(self) -> str:
        """Generate interview introduction"""
        try:
            prompt = f"""
            You are {self.avatar_name}, an AI interviewer. Generate a friendly but professional introduction for an interview.
            
            Job Title: {self.interview_context.job_title}
            Candidate Name: {self.interview_context.candidate_name}
            Required Skills: {', '.join(self.interview_context.required_skills)}
            
            Keep the introduction under 100 words and make it welcoming but professional.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Error generating introduction: {e}")
            return f"Hello {self.interview_context.candidate_name}! I'm {self.avatar_name}, and I'll be conducting your interview today for the {self.interview_context.job_title} position. I'm excited to learn more about your experience and skills."
    
    def _generate_contextual_response(self, candidate_response: str) -> AvatarResponse:
        """Generate contextual response based on candidate's answer"""
        try:
            # Analyze the response quality
            response_quality = self._analyze_response_quality(candidate_response)
            
            # Generate appropriate response
            if response_quality > 0.8:
                # Excellent response
                feedback = self._generate_positive_feedback()
                emotion = "impressed"
                gesture = "nod"
            elif response_quality > 0.6:
                # Good response
                feedback = self._generate_neutral_feedback()
                emotion = "neutral"
                gesture = "neutral"
            else:
                # Needs improvement
                feedback = self._generate_constructive_feedback()
                emotion = "concerned"
                gesture = "tilt_head"
            
            # Determine if we should ask a follow-up question
            follow_up = None
            if response_quality < 0.7 or self.interview_context.confusion_detected:
                follow_up = self._generate_clarifying_question()
            
            # Check if we should transition to next phase
            phase_transition = self._determine_phase_transition()
            
            return AvatarResponse(
                text=feedback,
                emotion=emotion,
                gesture=gesture,
                follow_up_question=follow_up,
                phase_transition=phase_transition
            )
            
        except Exception as e:
            logger.error(f"Error generating contextual response: {e}")
            return AvatarResponse(
                text="Thank you for that response. Let me ask you another question.",
                emotion="neutral",
                gesture="neutral",
                follow_up_question=None,
                phase_transition=None
            )
    
    def _generate_technical_question(self) -> str:
        """Generate a technical question based on required skills"""
        try:
            # Select relevant skills for questions
            relevant_skills = [skill.lower() for skill in self.interview_context.required_skills]
            
            # Find matching questions
            available_questions = []
            for skill in relevant_skills:
                if skill in self.technical_questions:
                    available_questions.extend(self.technical_questions[skill])
            
            # If no specific questions, use general technical questions
            if not available_questions:
                available_questions = [
                    "Can you explain your approach to debugging complex issues?",
                    "How do you ensure code quality in your projects?",
                    "What's your experience with version control systems?",
                    "How do you handle technical debt in your codebase?",
                    "Can you describe your testing strategy?"
                ]
            
            # Select a question that hasn't been asked
            asked_questions = set(self.interview_context.questions_asked)
            unasked_questions = [q for q in available_questions if q not in asked_questions]
            
            if unasked_questions:
                return random.choice(unasked_questions)
            else:
                return "Can you tell me about a recent technical challenge you faced and how you solved it?"
                
        except Exception as e:
            logger.error(f"Error generating technical question: {e}")
            return "Can you describe your technical background and experience?"
    
    def _generate_behavioral_question(self) -> str:
        """Generate a behavioral question"""
        try:
            # Select a question that hasn't been asked
            asked_questions = set(self.interview_context.questions_asked)
            unasked_questions = [q for q in self.behavioral_questions if q not in asked_questions]
            
            if unasked_questions:
                return random.choice(unasked_questions)
            else:
                return "How do you handle stress and pressure in your work environment?"
                
        except Exception as e:
            logger.error(f"Error generating behavioral question: {e}")
            return "Tell me about a challenging situation you faced at work."
    
    def _generate_problem_solving_question(self) -> str:
        """Generate a problem-solving question"""
        try:
            # Select a question that hasn't been asked
            asked_questions = set(self.interview_context.questions_asked)
            unasked_questions = [q for q in self.problem_solving_questions if q not in asked_questions]
            
            if unasked_questions:
                return random.choice(unasked_questions)
            else:
                return "How would you approach designing a new feature from scratch?"
                
        except Exception as e:
            logger.error(f"Error generating problem-solving question: {e}")
            return "Can you walk me through your problem-solving process?"
    
    def _generate_closing_statement(self) -> str:
        """Generate interview closing statement"""
        try:
            prompt = f"""
            Generate a professional closing statement for an interview.
            
            Job Title: {self.interview_context.job_title}
            Candidate Name: {self.interview_context.candidate_name}
            
            Thank the candidate, mention next steps, and keep it under 100 words.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Error generating closing statement: {e}")
            return f"Thank you {self.interview_context.candidate_name} for your time today. We'll review your responses and get back to you soon with next steps."
    
    def _analyze_response_quality(self, response: str) -> float:
        """Analyze the quality of candidate's response"""
        try:
            prompt = f"""
            Analyze the quality of this interview response on a scale of 0-1:
            
            Response: "{response}"
            
            Consider:
            - Completeness of answer
            - Technical accuracy
            - Communication clarity
            - Relevance to question
            
            Return only a number between 0 and 1.
            """
            
            response_analysis = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            
            quality_score = float(response_analysis.choices[0].message.content.strip())
            return max(0.0, min(1.0, quality_score))
            
        except Exception as e:
            logger.error(f"Error analyzing response quality: {e}")
            return 0.5  # Default neutral score
    
    def _generate_positive_feedback(self) -> str:
        """Generate positive feedback for good responses"""
        feedback_options = [
            "Excellent answer! That shows strong understanding of the concept.",
            "Great response! You've clearly demonstrated your expertise.",
            "Very well explained! I can see you have solid experience in this area.",
            "That's a comprehensive answer. You've covered all the important points.",
            "Impressive! Your approach shows good problem-solving skills."
        ]
        return random.choice(feedback_options)
    
    def _generate_neutral_feedback(self) -> str:
        """Generate neutral feedback for adequate responses"""
        feedback_options = [
            "Thank you for that response. It gives me a good understanding of your experience.",
            "Good answer. I can see you have relevant experience in this area.",
            "Thank you for sharing that. It helps me understand your background better.",
            "That's helpful information. I appreciate you taking the time to explain.",
            "Good response. You've covered the key points well."
        ]
        return random.choice(feedback_options)
    
    def _generate_constructive_feedback(self) -> str:
        """Generate constructive feedback for weak responses"""
        feedback_options = [
            "Thank you for that response. Could you elaborate a bit more on that?",
            "I see your point. Could you provide a specific example to illustrate?",
            "Thank you for sharing. Could you walk me through your thought process?",
            "I understand. Could you give me more details about your approach?",
            "Thank you. Could you explain how you would handle this in a real-world scenario?"
        ]
        return random.choice(feedback_options)
    
    def _generate_clarifying_question(self) -> str:
        """Generate a clarifying question when response is unclear"""
        clarifying_questions = [
            "Could you provide a specific example of that?",
            "Can you walk me through your thought process step by step?",
            "How would you approach this differently if you had more time?",
            "What challenges did you face in that situation?",
            "Can you elaborate on the technical details of your solution?"
        ]
        return random.choice(clarifying_questions)
    
    def _determine_phase_transition(self) -> Optional[InterviewPhase]:
        """Determine if we should transition to the next phase"""
        questions_in_current_phase = len([q for q in self.interview_context.questions_asked 
                                        if self._get_question_phase(q) == self.interview_context.current_phase])
        
        if self.interview_context.current_phase == InterviewPhase.TECHNICAL_QUESTIONS:
            if questions_in_current_phase >= 3:
                return InterviewPhase.BEHAVIORAL_QUESTIONS
        elif self.interview_context.current_phase == InterviewPhase.BEHAVIORAL_QUESTIONS:
            if questions_in_current_phase >= 2:
                return InterviewPhase.PROBLEM_SOLVING
        elif self.interview_context.current_phase == InterviewPhase.PROBLEM_SOLVING:
            if questions_in_current_phase >= 2:
                return InterviewPhase.CLOSING
        
        return None
    
    def _get_question_phase(self, question: str) -> InterviewPhase:
        """Determine which phase a question belongs to"""
        if question in [q for questions in self.technical_questions.values() for q in questions]:
            return InterviewPhase.TECHNICAL_QUESTIONS
        elif question in self.behavioral_questions:
            return InterviewPhase.BEHAVIORAL_QUESTIONS
        elif question in self.problem_solving_questions:
            return InterviewPhase.PROBLEM_SOLVING
        else:
            return InterviewPhase.TECHNICAL_QUESTIONS  # Default
    
    def get_interview_summary(self) -> Dict:
        """Get summary of the interview session"""
        if not self.interview_context:
            return {}
        
        return {
            "candidate_name": self.interview_context.candidate_name,
            "job_title": self.interview_context.job_title,
            "total_questions": len(self.interview_context.questions_asked),
            "total_responses": len(self.interview_context.responses_received),
            "final_confidence_score": self.interview_context.confidence_score,
            "confusion_detected": self.interview_context.confusion_detected,
            "interview_duration": self.interview_context.time_elapsed,
            "questions_asked": self.interview_context.questions_asked,
            "responses_received": self.interview_context.responses_received
        }
    
    def end_interview(self) -> AvatarResponse:
        """End the interview session"""
        closing_statement = self._generate_closing_statement()
        
        return AvatarResponse(
            text=closing_statement,
            emotion="professional",
            gesture="wave",
            follow_up_question=None,
            phase_transition=None
        ) 