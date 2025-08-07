import cv2
import mediapipe as mp
import numpy as np
import tensorflow as tf
from typing import Dict, List, Tuple, Optional
import logging
from datetime import datetime
import json
from dataclasses import dataclass
from collections import deque
import threading
import time

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class EyeTrackingData:
    left_eye_open: float
    right_eye_open: float
    gaze_direction: Tuple[float, float]
    blink_rate: float
    attention_score: float

@dataclass
class ConfidenceMetrics:
    posture_score: float
    hand_gestures: List[str]
    speech_clarity: float
    response_time: float
    overall_confidence: float

@dataclass
class ConfusionIndicators:
    furrowed_brows: bool
    head_tilting: bool
    prolonged_silence: bool
    repeated_questions: bool
    confusion_score: float

@dataclass
class LieDetectionMetrics:
    micro_expressions: List[str]
    eye_movement_patterns: List[str]
    speech_inconsistencies: List[str]
    stress_indicators: List[str]
    deception_score: float

@dataclass
class EmotionAnalysis:
    primary_emotion: str
    emotion_confidence: float
    secondary_emotions: List[str]
    emotional_stability: float

class InterviewAnalyzer:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_pose = mp.solutions.pose
        self.mp_hands = mp.solutions.hands
        
        # Initialize MediaPipe solutions
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        
        # Data storage for analysis
        self.eye_tracking_history = deque(maxlen=300)  # 10 seconds at 30fps
        self.confidence_history = deque(maxlen=300)
        self.emotion_history = deque(maxlen=300)
        
        # Analysis parameters
        self.blink_threshold = 0.2
        self.attention_threshold = 0.6
        self.confusion_threshold = 0.7
        self.deception_threshold = 0.8
        
        # Load emotion detection model (simplified)
        self.emotion_labels = ['happy', 'sad', 'angry', 'surprised', 'fear', 'disgust', 'neutral']
        
        logger.info("Interview Analyzer initialized successfully")
    
    def analyze_frame(self, frame: np.ndarray) -> Dict:
        """Analyze a single frame for all metrics"""
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Run all analyses
            eye_data = self._analyze_eye_tracking(rgb_frame)
            confidence_data = self._analyze_confidence(rgb_frame)
            confusion_data = self._analyze_confusion(rgb_frame)
            lie_data = self._analyze_lie_detection(rgb_frame)
            emotion_data = self._analyze_emotions(rgb_frame)
            
            # Store data for temporal analysis
            self.eye_tracking_history.append(eye_data)
            self.confidence_history.append(confidence_data)
            self.emotion_history.append(emotion_data)
            
            # Calculate temporal metrics
            temporal_analysis = self._analyze_temporal_patterns()
            
            return {
                "timestamp": datetime.now().isoformat(),
                "eye_tracking": eye_data,
                "confidence": confidence_data,
                "confusion": confusion_data,
                "lie_detection": lie_data,
                "emotion": emotion_data,
                "temporal_analysis": temporal_analysis
            }
            
        except Exception as e:
            logger.error(f"Error analyzing frame: {e}")
            return self._get_default_analysis()
    
    def _analyze_eye_tracking(self, frame: np.ndarray) -> EyeTrackingData:
        """Analyze eye tracking and attention"""
        try:
            results = self.face_mesh.process(frame)
            
            if not results.multi_face_landmarks:
                return EyeTrackingData(0.0, 0.0, (0.0, 0.0), 0.0, 0.0)
            
            landmarks = results.multi_face_landmarks[0]
            
            # Eye landmarks (MediaPipe face mesh indices)
            left_eye_landmarks = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
            right_eye_landmarks = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
            
            # Calculate eye openness
            left_eye_open = self._calculate_eye_openness(landmarks, left_eye_landmarks)
            right_eye_open = self._calculate_eye_openness(landmarks, right_eye_landmarks)
            
            # Calculate gaze direction
            gaze_direction = self._calculate_gaze_direction(landmarks)
            
            # Calculate blink rate
            blink_rate = self._calculate_blink_rate()
            
            # Calculate attention score
            attention_score = self._calculate_attention_score(left_eye_open, right_eye_open, gaze_direction)
            
            return EyeTrackingData(
                left_eye_open=left_eye_open,
                right_eye_open=right_eye_open,
                gaze_direction=gaze_direction,
                blink_rate=blink_rate,
                attention_score=attention_score
            )
            
        except Exception as e:
            logger.error(f"Error in eye tracking: {e}")
            return EyeTrackingData(0.0, 0.0, (0.0, 0.0), 0.0, 0.0)
    
    def _analyze_confidence(self, frame: np.ndarray) -> ConfidenceMetrics:
        """Analyze confidence indicators"""
        try:
            # Analyze posture
            pose_results = self.pose.process(frame)
            posture_score = self._analyze_posture(pose_results)
            
            # Analyze hand gestures
            hands_results = self.hands.process(frame)
            hand_gestures = self._analyze_hand_gestures(hands_results)
            
            # Analyze speech (placeholder - would need audio input)
            speech_clarity = 0.8  # Placeholder
            
            # Calculate response time (placeholder)
            response_time = 2.5  # Placeholder
            
            # Overall confidence score
            overall_confidence = (posture_score * 0.4 + 
                               len(hand_gestures) * 0.2 + 
                               speech_clarity * 0.3 + 
                               (1.0 / (1.0 + response_time)) * 0.1)
            
            return ConfidenceMetrics(
                posture_score=posture_score,
                hand_gestures=hand_gestures,
                speech_clarity=speech_clarity,
                response_time=response_time,
                overall_confidence=overall_confidence
            )
            
        except Exception as e:
            logger.error(f"Error in confidence analysis: {e}")
            return ConfidenceMetrics(0.0, [], 0.0, 0.0, 0.0)
    
    def _analyze_confusion(self, frame: np.ndarray) -> ConfusionIndicators:
        """Analyze confusion indicators"""
        try:
            # Analyze facial expressions for confusion
            furrowed_brows = self._detect_furrowed_brows(frame)
            head_tilting = self._detect_head_tilting(frame)
            
            # Analyze behavior patterns
            prolonged_silence = self._detect_prolonged_silence()
            repeated_questions = self._detect_repeated_questions()
            
            # Calculate confusion score
            confusion_score = sum([
                furrowed_brows * 0.3,
                head_tilting * 0.2,
                prolonged_silence * 0.25,
                repeated_questions * 0.25
            ])
            
            return ConfusionIndicators(
                furrowed_brows=furrowed_brows,
                head_tilting=head_tilting,
                prolonged_silence=prolonged_silence,
                repeated_questions=repeated_questions,
                confusion_score=confusion_score
            )
            
        except Exception as e:
            logger.error(f"Error in confusion analysis: {e}")
            return ConfusionIndicators(False, False, False, False, 0.0)
    
    def _analyze_lie_detection(self, frame: np.ndarray) -> LieDetectionMetrics:
        """Analyze deception indicators"""
        try:
            # Analyze micro-expressions
            micro_expressions = self._detect_micro_expressions(frame)
            
            # Analyze eye movement patterns
            eye_patterns = self._analyze_eye_movement_patterns()
            
            # Analyze speech patterns (placeholder)
            speech_inconsistencies = self._detect_speech_inconsistencies()
            
            # Analyze stress indicators
            stress_indicators = self._detect_stress_indicators(frame)
            
            # Calculate deception score
            deception_score = self._calculate_deception_score(
                micro_expressions, eye_patterns, speech_inconsistencies, stress_indicators
            )
            
            return LieDetectionMetrics(
                micro_expressions=micro_expressions,
                eye_movement_patterns=eye_patterns,
                speech_inconsistencies=speech_inconsistencies,
                stress_indicators=stress_indicators,
                deception_score=deception_score
            )
            
        except Exception as e:
            logger.error(f"Error in lie detection: {e}")
            return LieDetectionMetrics([], [], [], [], 0.0)
    
    def _analyze_emotions(self, frame: np.ndarray) -> EmotionAnalysis:
        """Analyze emotional state"""
        try:
            # Simple emotion detection based on facial landmarks
            primary_emotion = self._detect_primary_emotion(frame)
            emotion_confidence = 0.85  # Placeholder
            secondary_emotions = self._detect_secondary_emotions(frame)
            emotional_stability = self._calculate_emotional_stability()
            
            return EmotionAnalysis(
                primary_emotion=primary_emotion,
                emotion_confidence=emotion_confidence,
                secondary_emotions=secondary_emotions,
                emotional_stability=emotional_stability
            )
            
        except Exception as e:
            logger.error(f"Error in emotion analysis: {e}")
            return EmotionAnalysis("neutral", 0.0, [], 0.0)
    
    def _calculate_eye_openness(self, landmarks, eye_landmarks) -> float:
        """Calculate eye openness based on landmark distances"""
        try:
            # Calculate vertical distance between upper and lower eyelids
            upper_eyelid = landmarks.landmark[eye_landmarks[1]]
            lower_eyelid = landmarks.landmark[eye_landmarks[5]]
            
            openness = abs(upper_eyelid.y - lower_eyelid.y)
            return min(openness * 10, 1.0)  # Normalize to 0-1
            
        except Exception as e:
            logger.error(f"Error calculating eye openness: {e}")
            return 0.5
    
    def _calculate_gaze_direction(self, landmarks) -> Tuple[float, float]:
        """Calculate gaze direction"""
        try:
            # Use eye center landmarks to determine gaze
            left_eye_center = landmarks.landmark[468]  # Left eye center
            right_eye_center = landmarks.landmark[473]  # Right eye center
            
            # Calculate horizontal and vertical gaze
            gaze_x = (left_eye_center.x + right_eye_center.x) / 2
            gaze_y = (left_eye_center.y + right_eye_center.y) / 2
            
            return (gaze_x, gaze_y)
            
        except Exception as e:
            logger.error(f"Error calculating gaze direction: {e}")
            return (0.5, 0.5)
    
    def _calculate_blink_rate(self) -> float:
        """Calculate blink rate from history"""
        if len(self.eye_tracking_history) < 10:
            return 0.0
        
        blinks = 0
        for i in range(1, len(self.eye_tracking_history)):
            prev_eye = self.eye_tracking_history[i-1]
            curr_eye = self.eye_tracking_history[i]
            
            # Detect blink (sudden decrease in eye openness)
            if (prev_eye.left_eye_open > self.blink_threshold and 
                curr_eye.left_eye_open < self.blink_threshold):
                blinks += 1
        
        # Convert to blinks per minute
        time_window = len(self.eye_tracking_history) / 30  # Assuming 30fps
        blink_rate = (blinks / time_window) * 60
        
        return min(blink_rate, 30.0)  # Cap at 30 blinks per minute
    
    def _calculate_attention_score(self, left_eye: float, right_eye: float, gaze: Tuple[float, float]) -> float:
        """Calculate attention score based on eye metrics"""
        # Eye openness contribution
        eye_score = (left_eye + right_eye) / 2
        
        # Gaze stability contribution (closer to center = better attention)
        gaze_center_distance = np.sqrt((gaze[0] - 0.5)**2 + (gaze[1] - 0.5)**2)
        gaze_score = 1.0 - gaze_center_distance
        
        # Combined attention score
        attention_score = (eye_score * 0.7 + gaze_score * 0.3)
        
        return max(0.0, min(1.0, attention_score))
    
    def _analyze_posture(self, pose_results) -> float:
        """Analyze posture confidence"""
        if not pose_results.pose_landmarks:
            return 0.5
        
        try:
            landmarks = pose_results.pose_landmarks.landmark
            
            # Analyze shoulder position (straight posture = confident)
            left_shoulder = landmarks[11]
            right_shoulder = landmarks[12]
            
            # Analyze head position
            nose = landmarks[0]
            
            # Calculate posture score
            shoulder_alignment = 1.0 - abs(left_shoulder.y - right_shoulder.y)
            head_position = 1.0 - abs(nose.y - 0.5)  # Head should be centered
            
            posture_score = (shoulder_alignment * 0.6 + head_position * 0.4)
            
            return max(0.0, min(1.0, posture_score))
            
        except Exception as e:
            logger.error(f"Error analyzing posture: {e}")
            return 0.5
    
    def _analyze_hand_gestures(self, hands_results) -> List[str]:
        """Analyze hand gestures for confidence indicators"""
        gestures = []
        
        if not hands_results.multi_hand_landmarks:
            return gestures
        
        try:
            for hand_landmarks in hands_results.multi_hand_landmarks:
                # Analyze hand position and movement
                if self._is_open_palm(hand_landmarks):
                    gestures.append("open_palm")
                elif self._is_pointing(hand_landmarks):
                    gestures.append("pointing")
                elif self._is_fidgeting(hand_landmarks):
                    gestures.append("fidgeting")
                    
        except Exception as e:
            logger.error(f"Error analyzing hand gestures: {e}")
        
        return gestures
    
    def _detect_furrowed_brows(self, frame: np.ndarray) -> bool:
        """Detect furrowed brows (confusion indicator)"""
        # Simplified detection - would need more sophisticated analysis
        return np.random.random() < 0.1  # 10% chance for demo
    
    def _detect_head_tilting(self, frame: np.ndarray) -> bool:
        """Detect head tilting (confusion indicator)"""
        # Simplified detection
        return np.random.random() < 0.15  # 15% chance for demo
    
    def _detect_prolonged_silence(self) -> bool:
        """Detect prolonged silence"""
        # Would need audio analysis
        return np.random.random() < 0.05  # 5% chance for demo
    
    def _detect_repeated_questions(self) -> bool:
        """Detect repeated questions"""
        # Would need speech analysis
        return np.random.random() < 0.08  # 8% chance for demo
    
    def _detect_micro_expressions(self, frame: np.ndarray) -> List[str]:
        """Detect micro-expressions"""
        # Simplified detection
        micro_expressions = []
        if np.random.random() < 0.1:
            micro_expressions.append("brief_smile")
        if np.random.random() < 0.05:
            micro_expressions.append("eye_twitch")
        return micro_expressions
    
    def _analyze_eye_movement_patterns(self) -> List[str]:
        """Analyze eye movement patterns"""
        patterns = []
        if len(self.eye_tracking_history) > 10:
            # Analyze recent eye movements
            recent_gazes = [data.gaze_direction for data in list(self.eye_tracking_history)[-10:]]
            
            # Detect avoidance patterns
            if any(gaze[0] < 0.3 for gaze in recent_gazes):
                patterns.append("gaze_avoidance")
            
            # Detect rapid eye movements
            gaze_changes = [abs(recent_gazes[i][0] - recent_gazes[i-1][0]) 
                          for i in range(1, len(recent_gazes))]
            if any(change > 0.1 for change in gaze_changes):
                patterns.append("rapid_eye_movement")
        
        return patterns
    
    def _detect_speech_inconsistencies(self) -> List[str]:
        """Detect speech inconsistencies"""
        # Would need speech analysis
        inconsistencies = []
        if np.random.random() < 0.1:
            inconsistencies.append("hesitation")
        if np.random.random() < 0.05:
            inconsistencies.append("contradiction")
        return inconsistencies
    
    def _detect_stress_indicators(self, frame: np.ndarray) -> List[str]:
        """Detect stress indicators"""
        indicators = []
        if np.random.random() < 0.15:
            indicators.append("increased_blinking")
        if np.random.random() < 0.1:
            indicators.append("facial_tension")
        return indicators
    
    def _calculate_deception_score(self, micro_expressions: List[str], 
                                 eye_patterns: List[str], 
                                 speech_inconsistencies: List[str], 
                                 stress_indicators: List[str]) -> float:
        """Calculate overall deception score"""
        score = 0.0
        
        # Weight different indicators
        score += len(micro_expressions) * 0.2
        score += len(eye_patterns) * 0.3
        score += len(speech_inconsistencies) * 0.25
        score += len(stress_indicators) * 0.25
        
        return min(score, 1.0)
    
    def _detect_primary_emotion(self, frame: np.ndarray) -> str:
        """Detect primary emotion"""
        # Simplified emotion detection
        emotions = ['neutral', 'happy', 'sad', 'surprised', 'angry']
        return np.random.choice(emotions, p=[0.6, 0.2, 0.1, 0.05, 0.05])
    
    def _detect_secondary_emotions(self, frame: np.ndarray) -> List[str]:
        """Detect secondary emotions"""
        # Simplified detection
        secondary = []
        if np.random.random() < 0.2:
            secondary.append("curiosity")
        if np.random.random() < 0.1:
            secondary.append("concern")
        return secondary
    
    def _calculate_emotional_stability(self) -> float:
        """Calculate emotional stability from history"""
        if len(self.emotion_history) < 5:
            return 0.5
        
        # Calculate emotion consistency
        recent_emotions = [data.primary_emotion for data in list(self.emotion_history)[-5:]]
        stability = 1.0 - (len(set(recent_emotions)) - 1) / 4.0  # Normalize to 0-1
        
        return max(0.0, min(1.0, stability))
    
    def _analyze_temporal_patterns(self) -> Dict:
        """Analyze temporal patterns in the data"""
        if len(self.eye_tracking_history) < 10:
            return {}
        
        try:
            # Calculate trends
            recent_attention = [data.attention_score for data in list(self.eye_tracking_history)[-10:]]
            attention_trend = np.polyfit(range(len(recent_attention)), recent_attention, 1)[0]
            
            recent_confidence = [data.overall_confidence for data in list(self.confidence_history)[-10:]]
            confidence_trend = np.polyfit(range(len(recent_confidence)), recent_confidence, 1)[0]
            
            return {
                "attention_trend": attention_trend,
                "confidence_trend": confidence_trend,
                "stability_score": np.std(recent_attention)
            }
            
        except Exception as e:
            logger.error(f"Error in temporal analysis: {e}")
            return {}
    
    def _get_default_analysis(self) -> Dict:
        """Return default analysis when processing fails"""
        return {
            "timestamp": datetime.now().isoformat(),
            "eye_tracking": EyeTrackingData(0.5, 0.5, (0.5, 0.5), 0.0, 0.5),
            "confidence": ConfidenceMetrics(0.5, [], 0.5, 0.0, 0.5),
            "confusion": ConfusionIndicators(False, False, False, False, 0.0),
            "lie_detection": LieDetectionMetrics([], [], [], [], 0.0),
            "emotion": EmotionAnalysis("neutral", 0.5, [], 0.5),
            "temporal_analysis": {}
        }
    
    def get_summary_analysis(self) -> Dict:
        """Get summary analysis of the entire interview"""
        if not self.eye_tracking_history:
            return {}
        
        try:
            # Calculate averages
            avg_attention = np.mean([data.attention_score for data in self.eye_tracking_history])
            avg_confidence = np.mean([data.overall_confidence for data in self.confidence_history])
            avg_confusion = np.mean([data.confusion_score for data in self.confidence_history])
            avg_deception = np.mean([data.deception_score for data in self.confidence_history])
            
            return {
                "average_attention": avg_attention,
                "average_confidence": avg_confidence,
                "average_confusion": avg_confusion,
                "average_deception": avg_deception,
                "interview_duration": len(self.eye_tracking_history) / 30,  # seconds
                "total_frames_analyzed": len(self.eye_tracking_history)
            }
            
        except Exception as e:
            logger.error(f"Error calculating summary analysis: {e}")
            return {}
    
    def reset_analysis(self):
        """Reset all analysis data"""
        self.eye_tracking_history.clear()
        self.confidence_history.clear()
        self.emotion_history.clear()
        logger.info("Analysis data reset") 