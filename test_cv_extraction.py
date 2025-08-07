#!/usr/bin/env python3
"""
Test script to verify CV extraction improvements
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.ai_services.cv_analyzer import CVAnalyzer

def test_cv_extraction():
    """Test the improved CV extraction logic"""
    
    # Initialize the CV analyzer
    analyzer = CVAnalyzer(openai_api_key="test_key")
    
    # Sample CV text with real-looking data
    sample_cv_text = """
    Muhammad Hanan
    
    Email: muhammad.hanan@email.com
    Phone: +92-300-1234567
    Mobile: 0300-1234567
    
    Experience: 4 years in software development
    
    Skills: JavaScript, React, Node.js, Python
    
    Education: Bachelor's in Computer Science
    """
    
    # Extract CV data
    cv_data = analyzer._basic_cv_parsing(sample_cv_text)
    
    print("=== CV Extraction Test Results ===")
    print(f"Name: {cv_data.name}")
    print(f"Email: {cv_data.email}")
    print(f"Phone: {cv_data.phone}")
    print(f"Experience: {cv_data.experience_years} years")
    print(f"Skills: {cv_data.skills}")
    print("==================================")
    
    # Test with example.com email to ensure it's filtered out
    sample_cv_with_example = """
    John Doe
    
    Email: john.doe@example.com
    Phone: +1-555-123-4567
    
    Experience: 2 years
    """
    
    cv_data_example = analyzer._basic_cv_parsing(sample_cv_with_example)
    
    print("\n=== Test with example.com email ===")
    print(f"Name: {cv_data_example.name}")
    print(f"Email: {cv_data_example.email}")
    print(f"Phone: {cv_data_example.phone}")
    print("===================================")

if __name__ == "__main__":
    test_cv_extraction() 