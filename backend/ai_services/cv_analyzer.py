import openai
import spacy
import numpy as np
from typing import List, Dict, Tuple, Optional
from pydantic import BaseModel
import json
import re
from pathlib import Path
import PyPDF2
import docx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import logging
from datetime import datetime
import io

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JobDescription(BaseModel):
    title: str
    description: str
    requirements: List[str]
    skills_required: List[str]
    experience_years: int
    education_level: str

class CVData(BaseModel):
    name: str
    email: str = ""
    phone: str = ""
    experience_years: int
    education: str
    skills: List[str]
    experience: List[str]
    projects: List[str]
    certifications: List[str]
    raw_text: str

class CVAnalyzer:
    def __init__(self, openai_api_key: str):
        # Handle missing or invalid API key
        if not openai_api_key or openai_api_key == "your_openai_api_key_here":
            logger.warning("OpenAI API key not provided or invalid, using fallback parsing")
            self.openai_client = None
        else:
            try:
                self.openai_client = openai.OpenAI(api_key=openai_api_key)
            except Exception as e:
                logger.warning(f"Failed to initialize OpenAI client: {e}, using fallback parsing")
                self.openai_client = None
        
        self.nlp = spacy.load("en_core_web_sm")
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        
    def extract_text_from_file(self, file_path: str) -> str:
        """Extract text from various file formats (PDF, DOCX, TXT) with improved error handling"""
        file_path = Path(file_path)
        
        try:
            logger.info(f"Extracting text from: {file_path}")
            
            if file_path.suffix.lower() == '.pdf':
                text = self._extract_from_pdf(file_path)
            elif file_path.suffix.lower() in ['.docx', '.doc']:
                text = self._extract_from_docx(file_path)
            elif file_path.suffix.lower() == '.txt':
                text = self._extract_from_txt(file_path)
            else:
                raise ValueError(f"Unsupported file format: {file_path.suffix}")
            
            # Ensure we return a valid string
            if text is None or not text.strip():
                logger.warning(f"No text extracted from {file_path}, using fallback")
                return "No text content found in document"
            
            logger.info(f"Successfully extracted {len(text)} characters from {file_path}")
            logger.info(f"First 300 chars: {text[:300]}")
            
            return text.strip()
            
        except Exception as e:
            logger.error(f"Error extracting text from {file_path}: {e}")
            return "Error reading document content"
    
    def _extract_from_pdf(self, file_path: Path) -> str:
        """Extract text from PDF file with improved error handling"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                    logger.info(f"Extracted page {page_num + 1}: {len(page_text)} characters")
                return text
        except Exception as e:
            logger.error(f"Error extracting text from PDF {file_path}: {e}")
            return ""
    
    def _extract_from_docx(self, file_path: Path) -> str:
        """Extract text from DOCX file with improved error handling"""
        try:
            # Check if file exists and is readable
            if not file_path.exists():
                logger.error(f"DOCX file does not exist: {file_path}")
                return ""
            
            # Read the document
            doc = docx.Document(file_path)
            text = ""
            
            # Extract text from paragraphs
            for para in doc.paragraphs:
                if para.text.strip():
                    text += para.text + "\n"
            
            # Extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text += cell.text + "\n"
            
            logger.info(f"Extracted {len(text)} characters from DOCX")
            return text
            
        except Exception as e:
            logger.error(f"Error extracting text from DOCX {file_path}: {e}")
            return ""
    
    def _extract_from_txt(self, file_path: Path) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            logger.error(f"Error extracting text from TXT {file_path}: {e}")
            return ""
    
    def parse_job_description(self, job_text: str) -> JobDescription:
        """Parse job description using AI to extract structured information"""
        # If OpenAI is not available, use basic parsing
        if not self.openai_client:
            logger.info("Using basic job parsing (OpenAI not available)")
            return self._basic_job_parsing(job_text)
        
        try:
            prompt = f"""
            Analyze the following job description and extract structured information:
            
            {job_text}
            
            Please provide the following information in JSON format:
            {{
                "title": "Job title",
                "description": "Job description",
                "requirements": ["requirement1", "requirement2", ...],
                "skills_required": ["skill1", "skill2", ...],
                "experience_years": number,
                "education_level": "Education level required"
            }}
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            
            result = json.loads(response.choices[0].message.content)
            return JobDescription(**result)
            
        except Exception as e:
            logger.error(f"Error parsing job description: {e}")
            return self._basic_job_parsing(job_text)
    
    def _basic_job_parsing(self, job_text: str) -> JobDescription:
        """Basic job parsing as fallback"""
        # Extract common patterns
        lines = job_text.split('\n')
        title = lines[0] if lines else "Unknown Position"
        
        # Extract skills using keyword matching
        skill_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node.js',
            'sql', 'mongodb', 'postgresql', 'aws', 'azure', 'docker', 'kubernetes',
            'machine learning', 'ai', 'data science', 'analytics', 'agile', 'scrum'
        ]
        
        skills_found = []
        for skill in skill_keywords:
            if skill.lower() in job_text.lower():
                skills_found.append(skill)
        
        return JobDescription(
            title=title,
            description=job_text,
            requirements=[],
            skills_required=skills_found,
            experience_years=3,
            education_level="Bachelor's"
        )
    
    def extract_cv_data(self, cv_text: str) -> CVData:
        """Extract structured data from CV using AI"""
        # If OpenAI is not available, use basic parsing
        if not self.openai_client:
            logger.info("Using basic CV parsing (OpenAI not available)")
            return self._basic_cv_parsing(cv_text)
        
        try:
            prompt = f"""
            Extract structured information from this CV:
            
            {cv_text}
            
            Please provide the following information in JSON format:
            {{
                "name": "Full name",
                "email": "Email address",
                "phone": "Phone number",
                "experience_years": number,
                "education": "Education details",
                "skills": ["skill1", "skill2", ...],
                "experience": ["experience1", "experience2", ...],
                "projects": ["project1", "project2", ...],
                "certifications": ["cert1", "cert2", ...],
                "raw_text": "Original CV text"
            }}
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            
            result = json.loads(response.choices[0].message.content)
            result['raw_text'] = cv_text
            return CVData(**result)
            
        except Exception as e:
            logger.error(f"Error extracting CV data: {e}")
            return self._basic_cv_parsing(cv_text)
    
    def _basic_cv_parsing(self, cv_text: str) -> CVData:
        """Basic CV parsing as fallback with improved extraction and debugging"""
        logger.info(f"Starting CV parsing for text length: {len(cv_text)}")
        logger.info(f"First 200 chars: {cv_text[:200]}")

        # Extract email - improved pattern with better debugging and filtering
        email_patterns = [
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            r'Email[:\s]*([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,})',
            r'E-mail[:\s]*([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,})',
            r'Contact[:\s]*([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,})',
        ]
        
        email = ""
        for pattern in email_patterns:
            email_matches = re.findall(pattern, cv_text, re.IGNORECASE)
            for email_match in email_matches:
                # Clean up the email
                if isinstance(email_match, tuple):
                    email_candidate = email_match[0] if email_match else ""
                else:
                    email_candidate = email_match
                
                # Filter out example emails and common false positives
                email_candidate = email_candidate.strip()
                if (email_candidate and 
                    'example.com' not in email_candidate.lower() and
                    'test.com' not in email_candidate.lower() and
                    'sample.com' not in email_candidate.lower() and
                    'demo.com' not in email_candidate.lower() and
                    'placeholder' not in email_candidate.lower() and
                    len(email_candidate) > 5):
                    email = email_candidate
                    logger.info(f"Found valid email: {email} using pattern: {pattern}")
                    break
            if email:
                break
        
        # Extract phone - comprehensive patterns with better debugging and filtering
        phone_patterns = [
            r'Phone[:\s]*([+\d\s\-\(\)]+)',  # "Phone:" format
            r'Tel[:\s]*([+\d\s\-\(\)]+)',    # "Tel:" format
            r'Mobile[:\s]*([+\d\s\-\(\)]+)', # "Mobile:" format
            r'Contact[:\s]*([+\d\s\-\(\)]+)', # "Contact:" format
            r'(\d{3}[-.\s]?\d{3}[-.\s]?\d{4})',  # Simple 10-digit
            r'(\d{2,4}[-.\s]?\d{3,4}[-.\s]?\d{3,4})',  # UK format like 020 4061 4361
            r'(\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # US format
            r'(\+\d{1,3}[-.\s]?)?\d{2,4}[-.\s]?\d{3,4}[-.\s]?\d{3,4}',  # International
            r'(\+\d{1,3}[-.\s]?\d{1,4}[-.\s]?\d{1,4}[-.\s]?\d{1,4})',  # International
        ]
        
        phone = ""
        for pattern in phone_patterns:
            phone_matches = re.findall(pattern, cv_text, re.IGNORECASE)
            for phone_match in phone_matches:
                # Clean up the phone number
                if isinstance(phone_match, tuple):
                    phone_candidate = phone_match[0] if phone_match else ""
                else:
                    phone_candidate = phone_match
                
                # Clean phone number but preserve spaces and formatting
                phone_candidate = phone_candidate.strip()
                # Remove extra spaces but keep the basic format
                phone_candidate = re.sub(r'\s+', ' ', phone_candidate)
                
                # Filter out example phone numbers and validate
                if (phone_candidate and 
                    'example' not in phone_candidate.lower() and
                    'test' not in phone_candidate.lower() and
                    'sample' not in phone_candidate.lower() and
                    'demo' not in phone_candidate.lower() and
                    'placeholder' not in phone_candidate.lower() and
                    len(re.sub(r'[^\d]', '', phone_candidate)) >= 7):  # Minimum valid length
                    phone = phone_candidate
                    logger.info(f"Found valid phone: {phone} using pattern: {pattern}")
                    break
            if phone:
                break
        
        # Extract name - comprehensive patterns with better logic and debugging
        name_patterns = [
            r'Name[:\s]*([A-Za-z]+)',  # Single name like "Moh"
            r'Name[:\s]*([A-Za-z\s]+?)(?:\n|$|Email|Phone|Contact)',
            r'Full Name[:\s]*([A-Za-z\s]+?)(?:\n|$|Email|Phone|Contact)',
            r'Personal Details[:\s]*([A-Za-z\s]+?)(?:\n|$|Email|Phone|Contact)',
            r'^([A-Z][a-z]+\s+[A-Z][a-z]+)',  # First line with two capitalized words
            r'([A-Z][a-z]+\s+[A-Z][a-z]+)',   # Any two capitalized words
            r'^([A-Z][a-z]+)',  # Single capitalized word at start
        ]
        
        name = "Unknown"
        for pattern in name_patterns:
            name_match = re.search(pattern, cv_text, re.IGNORECASE | re.MULTILINE)
            if name_match:
                candidate_name = name_match.group(1).strip()
                # Validate name - allow single names and reasonable length
                # Filter out file names, document titles, and common false positives
                if (len(candidate_name) >= 2 and 
                    len(candidate_name) <= 50 and
                    'cv' not in candidate_name.lower() and
                    'resume' not in candidate_name.lower() and
                    'document' not in candidate_name.lower() and
                    'file' not in candidate_name.lower() and
                    '.' not in candidate_name and  # Avoid file extensions
                    not candidate_name.isdigit()):  # Avoid pure numbers
                    name = candidate_name
                    logger.info(f"Found name: {name} using pattern: {pattern}")
                    break
        
        # If still unknown, try to find any capitalized name pattern in the first few lines
        if name == "Unknown":
            # Look for common name patterns in the first few lines
            lines = cv_text.split('\n')[:10]  # Check first 10 lines
            for line in lines:
                line = line.strip()
                # Look for patterns like "John Doe" or "Doe, John" or single names like "Moh"
                # Filter out lines that look like file names or document titles
                if (line and 
                    'cv' not in line.lower() and
                    'resume' not in line.lower() and
                    'document' not in line.lower() and
                    '.' not in line and  # Avoid file extensions
                    not line.isdigit()):  # Avoid pure numbers
                    name_match = re.search(r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)', line)
                    if name_match:
                        candidate_name = name_match.group(1).strip()
                        if len(candidate_name) >= 2:
                            name = candidate_name
                            logger.info(f"Found name in lines: {name}")
                            break
        
        # Extract experience years - improved patterns with debugging
        experience_patterns = [
            r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?experience',
            r'experience[:\s]*(\d+)\s*(?:years?|yrs?)',
            r'(\d+)\s*(?:years?|yrs?)\s*(?:in\s*)?(?:the\s*)?(?:field|industry)',
            r'worked\s*(?:for\s*)?(\d+)\s*(?:years?|yrs?)',
            r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?(?:work|professional)',
            r'(\d+)\s*(?:years?|yrs?)\s*(?:in\s*)?(?:software|development|IT)',
        ]
        
        experience_years = 0
        for pattern in experience_patterns:
            exp_match = re.search(pattern, cv_text, re.IGNORECASE)
            if exp_match:
                try:
                    experience_years = int(exp_match.group(1))
                    logger.info(f"Found experience: {experience_years} years using pattern: {pattern}")
                    break
                except ValueError:
                    continue
        
        # If no experience found, try to estimate from dates
        if experience_years == 0:
            date_patterns = [
                r'(\d{4})\s*[-–]\s*(\d{4}|\bpresent\b)',
                r'(\d{4})\s*to\s*(\d{4}|\bpresent\b)',
                r'(\d{4})\s*-\s*(\d{4}|\bpresent\b)',
            ]
            
            for pattern in date_patterns:
                date_matches = re.findall(pattern, cv_text, re.IGNORECASE)
                if date_matches:
                    try:
                        current_year = datetime.now().year
                        total_years = 0
                        for start_year, end_year in date_matches:
                            start = int(start_year)
                            end = current_year if end_year.lower() == 'present' else int(end_year)
                            total_years += (end - start)
                        experience_years = max(0, total_years)
                        logger.info(f"Estimated experience from dates: {experience_years} years")
                        break
                    except ValueError:
                        continue
        
        # Extract skills - comprehensive list with debugging
        skill_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node.js', 'express',
            'django', 'flask', 'fastapi', 'spring', 'laravel', 'php', 'c#', 'c++', 'c',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'aws', 'azure', 'gcp',
            'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab', 'html', 'css',
            'sass', 'less', 'bootstrap', 'tailwind', 'jquery', 'ajax', 'rest', 'api',
            'graphql', 'microservices', 'serverless', 'lambda', 'ec2', 's3', 'rds',
            'machine learning', 'ml', 'ai', 'tensorflow', 'pytorch', 'scikit-learn',
            'pandas', 'numpy', 'matplotlib', 'seaborn', 'jupyter', 'data science',
            'statistics', 'probability', 'linear algebra', 'calculus', 'algorithms',
            'data structures', 'oop', 'design patterns', 'agile', 'scrum', 'kanban',
            'jira', 'confluence', 'slack', 'teams', 'zoom', 'figma', 'sketch', 'adobe',
            'photoshop', 'illustrator', 'in design', 'word', 'excel', 'powerpoint',
            'project management', 'leadership', 'team management', 'communication',
            'problem solving', 'analytical thinking', 'critical thinking', 'creativity',
            'adaptability', 'flexibility', 'time management', 'organization',
            'attention to detail', 'quality assurance', 'testing', 'unit testing',
            'integration testing', 'end-to-end testing', 'tdd', 'bdd', 'ci/cd',
            'devops', 'infrastructure', 'networking', 'security', 'cybersecurity',
            'blockchain', 'cryptocurrency', 'web3', 'metaverse', 'ar', 'vr', 'iot',
            'robotics', 'automation', 'rpa', 'chatbot', 'nlp', 'computer vision',
            'deep learning', 'neural networks', 'reinforcement learning', 'nlp',
            'natural language processing', 'computer vision', 'opencv', 'pytorch',
            'tensorflow', 'keras', 'spark', 'hadoop', 'kafka', 'elasticsearch',
            'logstash', 'kibana', 'grafana', 'prometheus', 'nagios', 'zabbix',
            'ansible', 'terraform', 'cloudformation', 'vpc', 'subnet', 'route53',
            'cloudfront', 'api gateway', 'lambda', 'dynamodb', 'sns', 'sqs', 'ses',
            'cloudwatch', 'x-ray', 'codecommit', 'codebuild', 'codedeploy', 'codepipeline'
        ]
        
        skills_found = []
        cv_text_lower = cv_text.lower()
        for skill in skill_keywords:
            if skill.lower() in cv_text_lower:
                skills_found.append(skill)
        
        logger.info(f"Found skills: {skills_found}")
        
        # Extract education
        education_patterns = [
            r'Education[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'Degree[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'Bachelor[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'Master[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'PhD[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'University[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
            r'College[:\s]*(.*?)(?:\n\n|\n[A-Z]|$)',
        ]
        
        education = ""
        for pattern in education_patterns:
            edu_match = re.search(pattern, cv_text, re.IGNORECASE | re.DOTALL)
            if edu_match:
                education = edu_match.group(1).strip()
                logger.info(f"Found education: {education}")
                break
        
        logger.info(f"Final extraction - Name: {name}, Email: {email}, Phone: {phone}, Experience: {experience_years} years")
        
        return CVData(
            name=name,
            email=email,
            phone=phone,
            experience_years=experience_years,
            education=education,
            skills=skills_found,
            experience=[],
            projects=[],
            certifications=[],
            raw_text=cv_text
        )
    
    def calculate_similarity_score(self, job: JobDescription, cv: CVData) -> float:
        """Calculate similarity score between job and CV with improved scoring"""
        # Combine all text for comparison
        job_text = f"{job.title} {job.description} {' '.join(job.skills_required)} {' '.join(job.requirements)}"
        cv_text = f"{cv.raw_text} {' '.join(cv.skills)} {' '.join(cv.experience)}"
        
        # Create TF-IDF vectors
        texts = [job_text, cv_text]
        tfidf_matrix = self.vectorizer.fit_transform(texts)
        
        # Calculate cosine similarity
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # Additional scoring factors with improved weights
        skill_match_score = self._calculate_skill_match(job.skills_required, cv.skills)
        experience_score = self._calculate_experience_match(job.experience_years, cv.experience_years)
        
        # Enhanced scoring with better weights
        final_score = (
            similarity * 0.3 + 
            skill_match_score * 0.4 + 
            experience_score * 0.3
        )
        
        # Boost score for high experience candidates
        if cv.experience_years >= 5:
            final_score *= 1.2  # 20% boost for experienced candidates
        
        # Boost score for candidates with many matching skills
        if len(cv.skills) >= 5:
            final_score *= 1.1  # 10% boost for skilled candidates
        
        return min(final_score, 1.0)
    
    def _calculate_skill_match(self, job_skills: List[str], cv_skills: List[str]) -> float:
        """Calculate skill match percentage with improved matching"""
        if not job_skills:
            return 0.5  # Default score if no job skills specified
        
        if not cv_skills:
            return 0.0
        
        # Normalize skills for better matching
        job_skills_normalized = [skill.lower().strip() for skill in job_skills]
        cv_skills_normalized = [skill.lower().strip() for skill in cv_skills]
        
        # Count exact matches
        exact_matches = 0
        for job_skill in job_skills_normalized:
            if job_skill in cv_skills_normalized:
                exact_matches += 1
        
        # Count partial matches (skills that contain job skill keywords)
        partial_matches = 0
        for job_skill in job_skills_normalized:
            for cv_skill in cv_skills_normalized:
                if job_skill in cv_skill or cv_skill in job_skill:
                    partial_matches += 1
                    break
        
        # Calculate match percentage
        total_matches = exact_matches + (partial_matches * 0.5)
        match_percentage = total_matches / len(job_skills)
        
        return min(match_percentage, 1.0)
    
    def _calculate_experience_match(self, required_years: int, actual_years: int) -> float:
        """Calculate experience match with improved scoring"""
        if required_years == 0:
            return 0.5  # Default score if no experience requirement
        
        if actual_years == 0:
            return 0.0
        
        # Calculate experience ratio
        experience_ratio = actual_years / required_years
        
        # Score based on experience ratio
        if experience_ratio >= 1.5:
            return 1.0  # Overqualified - perfect score
        elif experience_ratio >= 1.0:
            return 0.9  # Meets requirement - high score
        elif experience_ratio >= 0.7:
            return 0.7  # Close to requirement - good score
        elif experience_ratio >= 0.5:
            return 0.5  # Some experience - moderate score
        else:
            return 0.3  # Limited experience - low score
    
    def rank_candidates(self, job: JobDescription, cvs: List[CVData]) -> List[Tuple[CVData, float]]:
        """Rank candidates by similarity score"""
        scored_candidates = []
        
        for cv in cvs:
            score = self.calculate_similarity_score(job, cv)
            scored_candidates.append((cv, score))
        
        # Sort by score in descending order
        scored_candidates.sort(key=lambda x: x[1], reverse=True)
        
        return scored_candidates
    
    def select_top_candidates(self, ranked_candidates: List[Tuple[CVData, float]], top_n: int = 100) -> List[Tuple[CVData, float]]:
        """Select top N candidates"""
        return ranked_candidates[:top_n]
    
    def analyze_cv_batch(self, job_description: str, cv_files: List[str]) -> Dict:
        """Analyze a batch of CVs against a job description"""
        logger.info(f"Starting CV analysis for {len(cv_files)} candidates")
        
        # Parse job description
        job = self.parse_job_description(job_description)
        logger.info(f"Parsed job: {job.title}")
        
        # Process all CVs
        cv_data_list = []
        for cv_file in cv_files:
            try:
                cv_text = self.extract_text_from_file(cv_file)
                if cv_text and cv_text.strip():  # Ensure we have valid text
                    cv_data = self.extract_cv_data(cv_text)
                    cv_data_list.append(cv_data)
                    logger.info(f"Processed CV for: {cv_data.name}")
                else:
                    logger.warning(f"Empty or invalid text extracted from {cv_file}")
            except Exception as e:
                logger.error(f"Error processing CV {cv_file}: {e}")
                # Create a fallback CV data with empty strings instead of None
                fallback_cv = CVData(
                    name="Unknown",
                    email="",
                    phone="",
                    experience_years=0,
                    education="",
                    skills=[],
                    experience=[],
                    projects=[],
                    certifications=[],
                    raw_text=""
                )
                cv_data_list.append(fallback_cv)
        
        # If no valid CVs processed, return empty result
        if not cv_data_list:
            logger.warning("No valid CVs processed, returning empty result")
            return {
                "job": job,
                "total_candidates": 0,
                "top_candidates": [],
                "analysis_summary": {
                    "avg_score": 0.0,
                    "min_score": 0.0,
                    "max_score": 0.0
                }
            }
        
        # Rank candidates
        ranked_candidates = self.rank_candidates(job, cv_data_list)
        
        # Select top 100
        top_candidates = self.select_top_candidates(ranked_candidates, 100)
        
        logger.info(f"Analysis complete. Selected {len(top_candidates)} top candidates")
        
        # Calculate statistics safely
        if top_candidates:
            scores = [score for _, score in top_candidates]
            analysis_summary = {
                "avg_score": np.mean(scores),
                "min_score": min(scores),
                "max_score": max(scores)
            }
        else:
            analysis_summary = {
                "avg_score": 0.0,
                "min_score": 0.0,
                "max_score": 0.0
            }
        
        return {
            "job": job,
            "total_candidates": len(cv_data_list),
            "top_candidates": top_candidates,
            "analysis_summary": analysis_summary
        } 