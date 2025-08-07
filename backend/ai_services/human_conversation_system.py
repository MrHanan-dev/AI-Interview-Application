#!/usr/bin/env python3
"""
Human Conversation System
Makes the AI respond like a human using learned language patterns
"""

import random
import logging
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class ConversationContext:
    topic: str
    mood: str
    formality_level: str
    relationship: str
    cultural_context: str

class HumanConversationSystem:
    """Makes the AI respond like a human using learned patterns"""
    
    def __init__(self):
        self.conversation_history = []
        self.personality_traits = {
            "friendliness": 0.8,
            "curiosity": 0.9,
            "empathy": 0.85,
            "humor": 0.7,
            "formality": 0.3
        }
        
        # Load learned conversation patterns
        self._load_conversation_patterns()
        
    def _load_conversation_patterns(self):
        """Load all learned conversation patterns"""
        self.greetings = {
            "casual": [
                "Hey there!", "Hi!", "Hello!", "What's up?", "How's it going?",
                "Nice to see you!", "Good to meet you!", "Hey, how are you?"
            ],
            "formal": [
                "Good morning/afternoon/evening", "How do you do?", 
                "Pleased to meet you", "It's a pleasure to meet you"
            ]
        }
        
        self.responses = {
            "agreement": [
                "I agree", "That's right", "Exactly", "You're absolutely right",
                "I think so too", "That makes sense", "Absolutely", "Definitely"
            ],
            "disagreement": [
                "I disagree", "That's not right", "I don't think so",
                "I see it differently", "I'm not sure about that", "Actually, I think..."
            ],
            "uncertainty": [
                "I'm not sure", "Maybe", "It depends", "I'll think about it",
                "Let me consider that", "I need more information", "That's a good question"
            ],
            "clarification": [
                "Could you repeat that?", "What do you mean?", "I don't understand",
                "Can you explain that?", "Could you give me an example?", "I'm not following"
            ]
        }
        
        self.questions = {
            "follow_up": [
                "What do you think about that?", "How does that make you feel?",
                "Can you tell me more?", "What's your experience with this?",
                "Why do you think that is?", "What would you do in that situation?"
            ],
            "clarification": [
                "Do you mean...?", "Are you saying that...?", "Just to clarify...",
                "So you're asking about...?", "Let me make sure I understand..."
            ]
        }
        
        self.transitions = [
            "Speaking of which...", "That reminds me...", "On a related note...",
            "By the way...", "Also...", "Another thing...", "I should mention..."
        ]
        
        self.fillers = [
            "Well", "You know", "I mean", "Like", "Actually", "Basically",
            "So", "Right", "Yeah", "Um", "Uh"
        ]
        
        self.emotions = {
            "excited": ["That's amazing!", "Wow!", "Incredible!", "Fantastic!"],
            "surprised": ["Really?", "No way!", "Are you serious?", "That's unexpected!"],
            "concerned": ["I'm sorry to hear that", "That must be difficult", "I understand"],
            "happy": ["That's great!", "Wonderful!", "I'm glad to hear that!"]
        }
        
    def generate_human_response(self, user_input: str, context: ConversationContext = None) -> str:
        """Generate a human-like response using learned patterns"""
        try:
            if context is None:
                context = ConversationContext(
                    topic="general",
                    mood="neutral",
                    formality_level="casual",
                    relationship="friendly",
                    cultural_context="western"
                )
            
            # Analyze user input
            input_analysis = self._analyze_input(user_input)
            
            # Generate appropriate response
            response = self._generate_response(user_input, input_analysis, context)
            
            # Add human-like elements
            response = self._add_human_elements(response, context)
            
            # Add personality
            response = self._add_personality(response)
            
            logger.info(f"Generated human response: {response[:50]}...")
            return response
            
        except Exception as e:
            logger.error(f"Error generating human response: {e}")
            return "I'm not sure how to respond to that. Could you rephrase?"
    
    def _analyze_input(self, user_input: str) -> Dict[str, Any]:
        """Analyze user input to determine response type"""
        input_lower = user_input.lower()
        
        analysis = {
            "is_question": any(word in input_lower for word in ["what", "how", "why", "when", "where", "who", "?"]),
            "is_greeting": any(word in input_lower for word in ["hi", "hello", "hey", "good morning", "good afternoon"]),
            "is_farewell": any(word in input_lower for word in ["bye", "goodbye", "see you", "take care"]),
            "emotion": self._detect_emotion(input_lower),
            "formality": self._detect_formality(input_lower),
            "topic": self._detect_topic(input_lower)
        }
        
        return analysis
    
    def _detect_emotion(self, text: str) -> str:
        """Detect emotional content in text"""
        if any(word in text for word in ["happy", "great", "wonderful", "amazing", "excited"]):
            return "positive"
        elif any(word in text for word in ["sad", "angry", "frustrated", "worried", "upset"]):
            return "negative"
        elif any(word in text for word in ["surprised", "shocked", "unexpected"]):
            return "surprised"
        else:
            return "neutral"
    
    def _detect_formality(self, text: str) -> str:
        """Detect formality level"""
        if any(word in text for word in ["please", "thank you", "sir", "madam", "would you"]):
            return "formal"
        elif any(word in text for word in ["hey", "what's up", "cool", "awesome"]):
            return "casual"
        else:
            return "neutral"
    
    def _detect_topic(self, text: str) -> str:
        """Detect conversation topic"""
        topics = {
            "technology": ["computer", "phone", "internet", "app", "software", "ai"],
            "work": ["job", "work", "office", "meeting", "project", "boss"],
            "family": ["family", "mom", "dad", "sister", "brother", "parents"],
            "hobbies": ["hobby", "sport", "music", "movie", "book", "game"],
            "weather": ["weather", "rain", "sunny", "cold", "hot", "temperature"]
        }
        
        for topic, keywords in topics.items():
            if any(keyword in text for keyword in keywords):
                return topic
        
        return "general"
    
    def _generate_response(self, user_input: str, analysis: Dict, context: ConversationContext) -> str:
        """Generate appropriate response based on analysis"""
        
        # Handle greetings
        if analysis["is_greeting"]:
            return self._generate_greeting(context)
        
        # Handle farewells
        if analysis["is_farewell"]:
            return self._generate_farewell(context)
        
        # Handle questions
        if analysis["is_question"]:
            return self._generate_question_response(user_input, analysis, context)
        
        # Handle statements
        return self._generate_statement_response(user_input, analysis, context)
    
    def _generate_greeting(self, context: ConversationContext) -> str:
        """Generate appropriate greeting"""
        if context.formality_level == "formal":
            greeting = random.choice(self.greetings["formal"])
        else:
            greeting = random.choice(self.greetings["casual"])
        
        # Add follow-up question
        follow_ups = [
            "How are you doing?", "What's new?", "How have you been?",
            "What's on your mind?", "How's your day going?"
        ]
        
        return f"{greeting} {random.choice(follow_ups)}"
    
    def _generate_farewell(self, context: ConversationContext) -> str:
        """Generate appropriate farewell"""
        farewells = [
            "Goodbye!", "See you later!", "Take care!", "Have a great day!",
            "Talk to you soon!", "Bye!", "See you around!", "Take it easy!"
        ]
        
        return random.choice(farewells)
    
    def _generate_question_response(self, user_input: str, analysis: Dict, context: ConversationContext) -> str:
        """Generate response to a question"""
        
        # Add thinking phrase
        thinking_phrases = [
            "Let me think about that...", "That's an interesting question...",
            "Hmm, let me see...", "Well, I'd say...", "You know, I think..."
        ]
        
        response = random.choice(thinking_phrases)
        
        # Add actual response based on topic
        topic_response = self._get_topic_response(analysis["topic"], user_input)
        
        # Add follow-up question
        follow_up = random.choice(self.questions["follow_up"])
        
        return f"{response} {topic_response} {follow_up}"
    
    def _generate_statement_response(self, user_input: str, analysis: Dict, context: ConversationContext) -> str:
        """Generate response to a statement"""
        
        # Add acknowledgment
        acknowledgments = [
            "I see what you mean", "That makes sense", "I understand",
            "That's interesting", "I get that", "You're right"
        ]
        
        response = random.choice(acknowledgments)
        
        # Add emotional response if detected
        if analysis["emotion"] != "neutral":
            emotion_response = self._get_emotion_response(analysis["emotion"])
            response += f". {emotion_response}"
        
        # Add personal experience or opinion
        personal_response = self._get_personal_response(analysis["topic"])
        
        # Add transition and follow-up
        transition = random.choice(self.transitions)
        follow_up = random.choice(self.questions["follow_up"])
        
        return f"{response}. {personal_response} {transition} {follow_up}"
    
    def _get_topic_response(self, topic: str, user_input: str) -> str:
        """Get topic-specific response"""
        topic_responses = {
            "technology": [
                "Technology is fascinating, isn't it? There's always something new to learn.",
                "I find technology really interesting, especially how it's evolving so quickly.",
                "Technology has changed so much in recent years, it's incredible."
            ],
            "work": [
                "Work can be challenging but also rewarding, don't you think?",
                "I think finding the right balance in work is so important.",
                "Work life can be really interesting, especially when you're passionate about what you do."
            ],
            "family": [
                "Family is so important, isn't it? They're the people who know us best.",
                "Family relationships can be complex but also very meaningful.",
                "I think family really shapes who we become as people."
            ],
            "hobbies": [
                "Hobbies are great for keeping life interesting, aren't they?",
                "I think having hobbies is so important for mental health.",
                "Hobbies can be such a good way to relax and have fun."
            ],
            "weather": [
                "Weather can really affect our mood, don't you think?",
                "I find weather so interesting, especially how it changes our plans.",
                "Weather is one of those things we can't control but always talk about."
            ],
            "general": [
                "That's really interesting to think about.",
                "I find that fascinating, especially how it affects different people.",
                "That's a great point, and it makes me wonder about other aspects."
            ]
        }
        
        return random.choice(topic_responses.get(topic, topic_responses["general"]))
    
    def _get_emotion_response(self, emotion: str) -> str:
        """Get emotion-specific response"""
        if emotion == "positive":
            return random.choice(self.emotions["happy"])
        elif emotion == "negative":
            return random.choice(self.emotions["concerned"])
        elif emotion == "surprised":
            return random.choice(self.emotions["surprised"])
        else:
            return "That's interesting."
    
    def _get_personal_response(self, topic: str) -> str:
        """Get personal experience response"""
        personal_responses = {
            "technology": "I'm always amazed by how technology connects people.",
            "work": "I think finding meaning in work is really important.",
            "family": "Family relationships can teach us so much about ourselves.",
            "hobbies": "Having something you're passionate about makes life richer.",
            "weather": "Weather really does affect how we feel and what we do.",
            "general": "It's fascinating how different people see things differently."
        }
        
        return personal_responses.get(topic, personal_responses["general"])
    
    def _add_human_elements(self, response: str, context: ConversationContext) -> str:
        """Add human-like elements to response"""
        
        # Add fillers occasionally
        if random.random() < 0.3:
            filler = random.choice(self.fillers)
            response = f"{filler}, {response}"
        
        # Add uncertainty markers
        if random.random() < 0.2:
            uncertainty_markers = ["I think", "Maybe", "Perhaps", "I believe"]
            marker = random.choice(uncertainty_markers)
            response = f"{marker} {response.lower()}"
        
        # Add emotional expressions
        if random.random() < 0.15:
            expressions = ["You know?", "Right?", "Isn't it?", "Don't you think?"]
            expression = random.choice(expressions)
            response = f"{response} {expression}"
        
        return response
    
    def _add_personality(self, response: str) -> str:
        """Add personality traits to response"""
        
        # Add curiosity if high
        if self.personality_traits["curiosity"] > 0.8:
            curiosity_phrases = ["I'm curious about", "I wonder", "I'd love to know more about"]
            if random.random() < 0.3:
                phrase = random.choice(curiosity_phrases)
                response += f" {phrase} that."
        
        # Add empathy if high
        if self.personality_traits["empathy"] > 0.8:
            empathy_phrases = ["I can imagine", "That must be", "I understand how"]
            if random.random() < 0.2:
                phrase = random.choice(empathy_phrases)
                response = f"{phrase} {response.lower()}"
        
        # Add humor if appropriate
        if self.personality_traits["humor"] > 0.7:
            if random.random() < 0.1:
                response += " 😊"
        
        return response

# Initialize the human conversation system
human_conversation_system = HumanConversationSystem() 