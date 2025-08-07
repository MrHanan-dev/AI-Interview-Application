import os
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

class Settings:
    """Application settings and configuration"""
    
    # MongoDB Configuration
    MONGODB_URI: str = os.getenv(
        "MONGODB_URI", 
        "mongodb+srv://muhammadhanan23230:Hanan123@cluster0.nlvgumr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    )
    MONGODB_DATABASE: str = os.getenv("MONGODB_DATABASE", "ai_interview_system")
    
    # OpenAI Configuration
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    
    # Email Configuration
    EMAIL_SMTP_SERVER: str = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
    EMAIL_SMTP_PORT: int = int(os.getenv("EMAIL_SMTP_PORT", "587"))
    EMAIL_USERNAME: Optional[str] = os.getenv("EMAIL_USERNAME")
    EMAIL_PASSWORD: Optional[str] = os.getenv("EMAIL_PASSWORD")
    
    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ai_interview.db")
    
    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here")
    
    # File Upload Settings
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads")
    MAX_FILE_SIZE: int = int(os.getenv("MAX_FILE_SIZE", "10485760"))  # 10MB
    ALLOWED_EXTENSIONS: set = {".pdf", ".doc", ".docx", ".txt", ".jpg", ".jpeg", ".png"}
    
    # AI Model Settings
    BASE_MODEL: str = os.getenv("BASE_MODEL", "microsoft/DialoGPT-medium")
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "1000"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.7"))
    
    # Conscious Avatar Settings
    CONSCIOUSNESS_LEVEL: str = os.getenv("CONSCIOUSNESS_LEVEL", "conscious")
    LEARNING_MODE: str = os.getenv("LEARNING_MODE", "continuous")
    WORKING_MEMORY_SIZE: int = int(os.getenv("WORKING_MEMORY_SIZE", "1000"))
    LONG_TERM_MEMORY_SIZE: int = int(os.getenv("LONG_TERM_MEMORY_SIZE", "10000"))
    CONSCIOUSNESS_STREAM_SIZE: int = int(os.getenv("CONSCIOUSNESS_STREAM_SIZE", "10000"))
    
    # Computer Vision Settings
    FACE_DETECTION_CONFIDENCE: float = float(os.getenv("FACE_DETECTION_CONFIDENCE", "0.5"))
    EMOTION_DETECTION_ENABLED: bool = os.getenv("EMOTION_DETECTION_ENABLED", "True").lower() == "true"
    EYE_TRACKING_ENABLED: bool = os.getenv("EYE_TRACKING_ENABLED", "True").lower() == "true"
    
    # Interview Settings
    DEFAULT_INTERVIEW_DURATION: int = int(os.getenv("DEFAULT_INTERVIEW_DURATION", "30"))  # minutes
    MAX_QUESTIONS_PER_INTERVIEW: int = int(os.getenv("MAX_QUESTIONS_PER_INTERVIEW", "10"))
    MIN_RESPONSE_TIME: int = int(os.getenv("MIN_RESPONSE_TIME", "5"))  # seconds
    
    # Report Settings
    REPORT_TEMPLATE_DIR: str = os.getenv("REPORT_TEMPLATE_DIR", "templates/reports")
    REPORT_OUTPUT_DIR: str = os.getenv("REPORT_OUTPUT_DIR", "reports")
    
    # Security Settings
    CORS_ORIGINS: list = os.getenv("CORS_ORIGINS", "*").split(",")
    RATE_LIMIT_PER_MINUTE: int = int(os.getenv("RATE_LIMIT_PER_MINUTE", "100"))
    
    @classmethod
    def validate_settings(cls) -> dict:
        """Validate and return settings status"""
        validation_results = {
            "mongodb": {
                "uri": bool(cls.MONGODB_URI),
                "database": bool(cls.MONGODB_DATABASE)
            },
            "openai": {
                "api_key": bool(cls.OPENAI_API_KEY)
            },
            "email": {
                "username": bool(cls.EMAIL_USERNAME),
                "password": bool(cls.EMAIL_PASSWORD)
            },
            "application": {
                "debug": cls.DEBUG,
                "secret_key": bool(cls.SECRET_KEY != "your-secret-key-here")
            }
        }
        
        return validation_results
    
    @classmethod
    def get_mongodb_config(cls) -> dict:
        """Get MongoDB configuration"""
        return {
            "uri": cls.MONGODB_URI,
            "database": cls.MONGODB_DATABASE,
            "options": {
                "serverSelectionTimeoutMS": 5000,
                "connectTimeoutMS": 10000,
                "socketTimeoutMS": 10000
            }
        }
    
    @classmethod
    def get_ai_config(cls) -> dict:
        """Get AI configuration"""
        return {
            "openai_api_key": cls.OPENAI_API_KEY,
            "base_model": cls.BASE_MODEL,
            "max_tokens": cls.MAX_TOKENS,
            "temperature": cls.TEMPERATURE
        }
    
    @classmethod
    def get_conscious_avatar_config(cls) -> dict:
        """Get conscious avatar configuration"""
        return {
            "consciousness_level": cls.CONSCIOUSNESS_LEVEL,
            "learning_mode": cls.LEARNING_MODE,
            "working_memory_size": cls.WORKING_MEMORY_SIZE,
            "long_term_memory_size": cls.LONG_TERM_MEMORY_SIZE,
            "consciousness_stream_size": cls.CONSCIOUSNESS_STREAM_SIZE
        }

# Global settings instance
settings = Settings() 