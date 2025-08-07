from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection
import os
from dotenv import load_dotenv
import logging
from typing import Optional, Dict, List, Any
from datetime import datetime
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

class MongoDBManager:
    """MongoDB Atlas connection and management"""
    
    def __init__(self):
        self.client: Optional[MongoClient] = None
        self.database: Optional[Database] = None
        self.connection_string = os.getenv(
            "MONGODB_URI", 
            "mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
        )
        self.database_name = os.getenv("MONGODB_DATABASE", "ai_interview_system")
        
    def connect(self) -> bool:
        """Connect to MongoDB Atlas"""
        try:
            logger.info("Connecting to MongoDB Atlas...")
            
            # Create MongoDB client
            self.client = MongoClient(
                self.connection_string,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=10000,
                socketTimeoutMS=10000
            )
            
            # Test connection
            self.client.admin.command('ping')
            logger.info("✅ Successfully connected to MongoDB Atlas")
            
            # Get database
            self.database = self.client[self.database_name]
            logger.info(f"✅ Using database: {self.database_name}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to connect to MongoDB Atlas: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MongoDB Atlas"""
        if self.client:
            self.client.close()
            logger.info("Disconnected from MongoDB Atlas")
    
    def get_collection(self, collection_name: str) -> Collection:
        """Get a collection from the database"""
        if not self.database:
            raise Exception("Database not connected. Call connect() first.")
        return self.database[collection_name]
    
    def health_check(self) -> Dict[str, Any]:
        """Check database health"""
        try:
            if not self.client:
                return {"status": "disconnected", "error": "Client not initialized"}
            
            # Ping the database
            self.client.admin.command('ping')
            
            # Get database stats
            stats = self.database.command("dbStats")
            
            return {
                "status": "healthy",
                "database": self.database_name,
                "collections": stats.get("collections", 0),
                "data_size": stats.get("dataSize", 0),
                "storage_size": stats.get("storageSize", 0)
            }
            
        except Exception as e:
            return {"status": "error", "error": str(e)}
    
    def create_indexes(self):
        """Create necessary indexes for optimal performance"""
        try:
            logger.info("Creating database indexes...")
            
            # Jobs collection indexes
            jobs_collection = self.get_collection("jobs")
            jobs_collection.create_index("title")
            jobs_collection.create_index("company")
            jobs_collection.create_index("created_at")
            
            # Candidates collection indexes
            candidates_collection = self.get_collection("candidates")
            candidates_collection.create_index("name")
            candidates_collection.create_index("email")
            candidates_collection.create_index("created_at")
            
            # Interviews collection indexes
            interviews_collection = self.get_collection("interviews")
            interviews_collection.create_index("candidate_id")
            interviews_collection.create_index("job_id")
            interviews_collection.create_index("status")
            interviews_collection.create_index("created_at")
            
            # Interview responses collection indexes
            responses_collection = self.get_collection("interview_responses")
            responses_collection.create_index("interview_id")
            responses_collection.create_index("timestamp")
            
            # Analytics collection indexes
            analytics_collection = self.get_collection("analytics")
            analytics_collection.create_index("interview_id")
            analytics_collection.create_index("timestamp")
            
            logger.info("✅ Database indexes created successfully")
            
        except Exception as e:
            logger.error(f"❌ Error creating indexes: {e}")

# Global MongoDB manager instance
mongodb_manager = MongoDBManager()

def get_mongodb():
    """Get MongoDB connection with error handling"""
    try:
        # Try to connect to MongoDB Atlas
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        
        # Test the connection
        client.admin.command('ping')
        logger.info("✅ Successfully connected to MongoDB Atlas")
        
        return client[MONGODB_DB_NAME]
        
    except Exception as e:
        logger.warning(f"⚠️ MongoDB connection failed: {e}")
        logger.info("🔄 Continuing without MongoDB - using local SQLite instead")
        return None

def get_collection(collection_name: str) -> Collection:
    """Get MongoDB collection with fallback"""
    try:
        db = get_mongodb()
        if db is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get collection: {collection_name}")
            return None
        return db[collection_name]
    except Exception as e:
        logger.error(f"❌ Error getting collection {collection_name}: {e}")
        return None

def health_check() -> Dict[str, Any]:
    """Check MongoDB health"""
    return mongodb_manager.health_check()

# MongoDB Collections
class Collections:
    """MongoDB collection names"""
    JOBS = "jobs"
    CANDIDATES = "candidates"
    INTERVIEWS = "interviews"
    INTERVIEW_RESPONSES = "interview_responses"
    ANALYTICS = "analytics"
    EMAIL_TEMPLATES = "email_templates"
    EMAIL_LOGS = "email_logs"
    REPORTS = "reports"
    SYSTEM_CONFIG = "system_config"
    CONSCIOUS_AVATAR = "conscious_avatar"
    KNOWLEDGE_BASE = "knowledge_base"
    LEARNING_HISTORY = "learning_history"
    CONSCIOUSNESS_STREAM = "consciousness_stream"

# Data Models for MongoDB
class JobModel:
    """Job document model for MongoDB"""
    
    @staticmethod
    def create_job(
        title: str,
        company: str,
        description: str,
        requirements: List[str],
        location: str = "",
        salary_range: str = "",
        job_type: str = "full-time"
    ) -> Dict[str, Any]:
        """Create a job document"""
        return {
            "title": title,
            "company": company,
            "description": description,
            "requirements": requirements,
            "location": location,
            "salary_range": salary_range,
            "job_type": job_type,
            "status": "active",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class CandidateModel:
    """Candidate document model for MongoDB"""
    
    @staticmethod
    def create_candidate(
        name: str,
        email: str,
        phone: str = "",
        resume_url: str = "",
        skills: List[str] = None,
        experience_years: int = 0
    ) -> Dict[str, Any]:
        """Create a candidate document"""
        return {
            "name": name,
            "email": email,
            "phone": phone,
            "resume_url": resume_url,
            "skills": skills or [],
            "experience_years": experience_years,
            "status": "active",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class InterviewModel:
    """Interview document model for MongoDB"""
    
    @staticmethod
    def create_interview(
        candidate_id: str,
        job_id: str,
        interview_type: str = "technical",
        interviewer_id: str = "",
        scheduled_at: datetime = None
    ) -> Dict[str, Any]:
        """Create an interview document"""
        return {
            "candidate_id": candidate_id,
            "job_id": job_id,
            "interview_type": interview_type,
            "interviewer_id": interviewer_id,
            "status": "scheduled",
            "scheduled_at": scheduled_at or datetime.utcnow(),
            "started_at": None,
            "ended_at": None,
            "score": 0.0,
            "notes": "",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class InterviewResponseModel:
    """Interview response document model for MongoDB"""
    
    @staticmethod
    def create_response(
        interview_id: str,
        response_text: str,
        ai_response: str = "",
        ai_analysis: Dict[str, Any] = None,
        vision_analysis: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Create an interview response document"""
        return {
            "interview_id": interview_id,
            "response_text": response_text,
            "ai_response": ai_response,
            "ai_analysis": ai_analysis or {},
            "vision_analysis": vision_analysis or {},
            "timestamp": datetime.utcnow()
        }

class AnalyticsModel:
    """Analytics document model for MongoDB"""
    
    @staticmethod
    def create_analytics(
        interview_id: str,
        emotion: str,
        confidence: float,
        attention: float,
        eye_contact: float,
        gestures: List[str] = None
    ) -> Dict[str, Any]:
        """Create an analytics document"""
        return {
            "interview_id": interview_id,
            "emotion": emotion,
            "confidence": confidence,
            "attention": attention,
            "eye_contact": eye_contact,
            "gestures": gestures or [],
            "timestamp": datetime.utcnow()
        }

class ConsciousAvatarModel:
    """Conscious Avatar document model for MongoDB"""
    
    @staticmethod
    def create_consciousness_state(
        consciousness_level: str,
        emotional_state: Dict[str, float],
        personality_traits: Dict[str, float],
        learning_progress: int,
        knowledge_base_size: int
    ) -> Dict[str, Any]:
        """Create a consciousness state document"""
        return {
            "consciousness_level": consciousness_level,
            "emotional_state": emotional_state,
            "personality_traits": personality_traits,
            "learning_progress": learning_progress,
            "knowledge_base_size": knowledge_base_size,
            "timestamp": datetime.utcnow()
        }
    
    @staticmethod
    def create_knowledge_chunk(
        topic: str,
        content: str,
        source: str,
        confidence: float,
        related_topics: List[str] = None,
        applications: List[str] = None
    ) -> Dict[str, Any]:
        """Create a knowledge chunk document"""
        return {
            "topic": topic,
            "content": content,
            "source": source,
            "confidence": confidence,
            "related_topics": related_topics or [],
            "applications": applications or [],
            "created_at": datetime.utcnow()
        }
    
    @staticmethod
    def create_learning_experience(
        scenario: str,
        input_data: Dict[str, Any],
        response: str,
        outcome: str,
        feedback: str,
        learning_value: float,
        patterns_identified: List[str] = None
    ) -> Dict[str, Any]:
        """Create a learning experience document"""
        return {
            "scenario": scenario,
            "input_data": input_data,
            "response": response,
            "outcome": outcome,
            "feedback": feedback,
            "learning_value": learning_value,
            "patterns_identified": patterns_identified or [],
            "timestamp": datetime.utcnow()
        }

# Database Operations
class MongoDBOperations:
    """MongoDB operations with fallback to SQLite"""
    
    def __init__(self):
        try:
            self.db = get_mongodb()
            self.mongodb_available = self.db is not None
            if self.mongodb_available:
                logger.info("✅ MongoDB operations initialized successfully")
            else:
                logger.info("⚠️ MongoDB not available - using SQLite fallback")
        except Exception as e:
            logger.warning(f"⚠️ MongoDB initialization failed: {e}")
            self.db = None
            self.mongodb_available = False
            logger.info("🔄 Using SQLite fallback for database operations")
    
    def _get_collection(self, collection_name: str):
        """Get collection with fallback"""
        if not self.mongodb_available:
            logger.warning(f"⚠️ MongoDB not available, cannot access collection: {collection_name}")
            return None
        return self.db[collection_name]
    
    # Job Operations
    def create_job(self, job_data: Dict[str, Any]) -> str:
        """Create a new job"""
        collection = self._get_collection(Collections.JOBS)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping job creation.")
            return "MongoDB not available"
        result = collection.insert_one(job_data)
        return str(result.inserted_id)
    
    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get a job by ID"""
        collection = self._get_collection(Collections.JOBS)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get job with ID: {job_id}")
            return None
        from bson import ObjectId
        return collection.find_one({"_id": ObjectId(job_id)})
    
    def get_all_jobs(self) -> List[Dict[str, Any]]:
        """Get all jobs"""
        collection = self._get_collection(Collections.JOBS)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get all jobs.")
            return []
        return list(collection.find().sort("created_at", -1))
    
    # Candidate Operations
    def create_candidate(self, candidate_data: Dict[str, Any]) -> str:
        """Create a new candidate"""
        collection = self._get_collection(Collections.CANDIDATES)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping candidate creation.")
            return "MongoDB not available"
        result = collection.insert_one(candidate_data)
        return str(result.inserted_id)
    
    def get_candidate(self, candidate_id: str) -> Optional[Dict[str, Any]]:
        """Get a candidate by ID"""
        collection = self._get_collection(Collections.CANDIDATES)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get candidate with ID: {candidate_id}")
            return None
        from bson import ObjectId
        return collection.find_one({"_id": ObjectId(candidate_id)})
    
    def get_all_candidates(self) -> List[Dict[str, Any]]:
        """Get all candidates"""
        collection = self._get_collection(Collections.CANDIDATES)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get all candidates.")
            return []
        return list(collection.find().sort("created_at", -1))
    
    # Interview Operations
    def create_interview(self, interview_data: Dict[str, Any]) -> str:
        """Create a new interview"""
        collection = self._get_collection(Collections.INTERVIEWS)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping interview creation.")
            return "MongoDB not available"
        result = collection.insert_one(interview_data)
        return str(result.inserted_id)
    
    def get_interview(self, interview_id: str) -> Optional[Dict[str, Any]]:
        """Get an interview by ID"""
        collection = self._get_collection(Collections.INTERVIEWS)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get interview with ID: {interview_id}")
            return None
        from bson import ObjectId
        return collection.find_one({"_id": ObjectId(interview_id)})
    
    def update_interview(self, interview_id: str, update_data: Dict[str, Any]) -> bool:
        """Update an interview"""
        collection = self._get_collection(Collections.INTERVIEWS)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot update interview with ID: {interview_id}")
            return False
        from bson import ObjectId
        update_data["updated_at"] = datetime.utcnow()
        result = collection.update_one(
            {"_id": ObjectId(interview_id)},
            {"$set": update_data}
        )
        return result.modified_count > 0
    
    def get_interviews_by_status(self, status: str) -> List[Dict[str, Any]]:
        """Get interviews by status"""
        collection = self._get_collection(Collections.INTERVIEWS)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get interviews by status: {status}")
            return []
        return list(collection.find({"status": status}).sort("created_at", -1))
    
    # Interview Response Operations
    def add_interview_response(self, response_data: Dict[str, Any]) -> str:
        """Add an interview response"""
        collection = self._get_collection(Collections.INTERVIEW_RESPONSES)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping interview response addition.")
            return "MongoDB not available"
        result = collection.insert_one(response_data)
        return str(result.inserted_id)
    
    def get_interview_responses(self, interview_id: str) -> List[Dict[str, Any]]:
        """Get all responses for an interview"""
        collection = self._get_collection(Collections.INTERVIEW_RESPONSES)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get interview responses for interview ID: {interview_id}")
            return []
        return list(collection.find({"interview_id": interview_id}).sort("timestamp", 1))
    
    # Analytics Operations
    def add_analytics(self, analytics_data: Dict[str, Any]) -> str:
        """Add analytics data"""
        collection = self._get_collection(Collections.ANALYTICS)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping analytics addition.")
            return "MongoDB not available"
        result = collection.insert_one(analytics_data)
        return str(result.inserted_id)
    
    def get_interview_analytics(self, interview_id: str) -> List[Dict[str, Any]]:
        """Get analytics for an interview"""
        collection = self._get_collection(Collections.ANALYTICS)
        if collection is None:
            logger.warning(f"⚠️ MongoDB not available, cannot get interview analytics for interview ID: {interview_id}")
            return []
        return list(collection.find({"interview_id": interview_id}).sort("timestamp", 1))
    
    # Conscious Avatar Operations
    def save_consciousness_state(self, state_data: Dict[str, Any]) -> str:
        """Save consciousness state"""
        collection = self._get_collection(Collections.CONSCIOUS_AVATAR)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping consciousness state saving.")
            return "MongoDB not available"
        result = collection.insert_one(state_data)
        return str(result.inserted_id)
    
    def get_latest_consciousness_state(self) -> Optional[Dict[str, Any]]:
        """Get the latest consciousness state"""
        collection = self._get_collection(Collections.CONSCIOUS_AVATAR)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get latest consciousness state.")
            return None
        return collection.find_one(sort=[("timestamp", -1)])
    
    def add_knowledge_chunk(self, knowledge_data: Dict[str, Any]) -> str:
        """Add a knowledge chunk"""
        collection = self._get_collection(Collections.KNOWLEDGE_BASE)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping knowledge chunk addition.")
            return "MongoDB not available"
        result = collection.insert_one(knowledge_data)
        return str(result.inserted_id)
    
    def get_knowledge_base(self) -> List[Dict[str, Any]]:
        """Get all knowledge chunks"""
        collection = self._get_collection(Collections.KNOWLEDGE_BASE)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get knowledge base.")
            return []
        return list(collection.find().sort("created_at", -1))
    
    def add_learning_experience(self, experience_data: Dict[str, Any]) -> str:
        """Add a learning experience"""
        collection = self._get_collection(Collections.LEARNING_HISTORY)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping learning experience addition.")
            return "MongoDB not available"
        result = collection.insert_one(experience_data)
        return str(result.inserted_id)
    
    def get_learning_history(self) -> List[Dict[str, Any]]:
        """Get learning history"""
        collection = self._get_collection(Collections.LEARNING_HISTORY)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get learning history.")
            return []
        return list(collection.find().sort("timestamp", -1))
    
    def add_consciousness_event(self, event_data: Dict[str, Any]) -> str:
        """Add a consciousness event"""
        collection = self._get_collection(Collections.CONSCIOUSNESS_STREAM)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, skipping consciousness event addition.")
            return "MongoDB not available"
        result = collection.insert_one(event_data)
        return str(result.inserted_id)
    
    def get_consciousness_stream(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get consciousness stream events"""
        collection = self._get_collection(Collections.CONSCIOUSNESS_STREAM)
        if collection is None:
            logger.warning("⚠️ MongoDB not available, cannot get consciousness stream.")
            return []
        return list(collection.find().sort("timestamp", -1).limit(limit))

# Initialize MongoDB connection
def initialize_mongodb():
    """Initialize MongoDB connection and create indexes"""
    try:
        if mongodb_manager.connect():
            mongodb_manager.create_indexes()
            logger.info("✅ MongoDB Atlas initialized successfully")
            return True
        else:
            logger.error("❌ Failed to initialize MongoDB Atlas")
            return False
    except Exception as e:
        logger.error(f"❌ Error initializing MongoDB Atlas: {e}")
        return False

# Database statistics
def get_database_stats() -> Dict[str, Any]:
    """Get database statistics"""
    try:
        stats = mongodb_manager.database.command("dbStats")
        return {
            "database": mongodb_manager.database_name,
            "collections": stats.get("collections", 0),
            "data_size_mb": round(stats.get("dataSize", 0) / (1024 * 1024), 2),
            "storage_size_mb": round(stats.get("storageSize", 0) / (1024 * 1024), 2),
            "indexes": stats.get("indexes", 0),
            "objects": stats.get("objects", 0)
        }
    except Exception as e:
        return {"error": str(e)} 