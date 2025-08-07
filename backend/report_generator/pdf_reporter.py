from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from typing import List, Dict, Optional
import os
from datetime import datetime
import json
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PDFReporter:
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize styles
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        
        logger.info("PDF Reporter initialized successfully")
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        )
        
        # Subtitle style
        self.subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceAfter=20,
            textColor=colors.darkblue
        )
        
        # Section style
        self.section_style = ParagraphStyle(
            'CustomSection',
            parent=self.styles['Heading3'],
            fontSize=14,
            spaceAfter=12,
            textColor=colors.darkgreen
        )
        
        # Body style
        self.body_style = ParagraphStyle(
            'CustomBody',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=6,
            alignment=TA_LEFT
        )
        
        # Highlight style
        self.highlight_style = ParagraphStyle(
            'CustomHighlight',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=6,
            textColor=colors.darkred,
            alignment=TA_LEFT
        )
    
    def generate_final_report(self, job_data: Dict, top_candidates: List[Dict], 
                            interview_analytics: Dict, report_metadata: Dict) -> str:
        """Generate comprehensive final report with top 3 candidates"""
        try:
            # Create filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"final_report_{job_data['title'].replace(' ', '_')}_{timestamp}.pdf"
            filepath = self.output_dir / filename
            
            # Create PDF document
            doc = SimpleDocTemplate(str(filepath), pagesize=A4, rightMargin=72, leftMargin=72, 
                                  topMargin=72, bottomMargin=18)
            
            # Build content
            story = []
            
            # Add title page
            story.extend(self._create_title_page(job_data))
            story.append(PageBreak())
            
            # Add executive summary
            story.extend(self._create_executive_summary(job_data, top_candidates))
            story.append(PageBreak())
            
            # Add detailed candidate analysis
            story.extend(self._create_candidate_analysis(top_candidates, interview_analytics))
            story.append(PageBreak())
            
            # Add interview analytics
            story.extend(self._create_interview_analytics(interview_analytics))
            story.append(PageBreak())
            
            # Add recommendations
            story.extend(self._create_recommendations(top_candidates, job_data))
            
            # Build PDF
            doc.build(story)
            
            logger.info(f"Final report generated: {filepath}")
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Error generating final report: {e}")
            return ""
    
    def generate_candidate_report(self, candidate_data: Dict, interview_data: Dict, 
                                analytics_data: Dict, screenshots: List[str] = None) -> str:
        """Generate individual candidate report"""
        try:
            # Create filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            candidate_name = candidate_data['name'].replace(' ', '_')
            filename = f"candidate_report_{candidate_name}_{timestamp}.pdf"
            filepath = self.output_dir / filename
            
            # Create PDF document
            doc = SimpleDocTemplate(str(filepath), pagesize=A4, rightMargin=72, leftMargin=72, 
                                  topMargin=72, bottomMargin=18)
            
            # Build content
            story = []
            
            # Add candidate overview
            story.extend(self._create_candidate_overview(candidate_data))
            story.append(PageBreak())
            
            # Add interview performance
            story.extend(self._create_interview_performance(interview_data, analytics_data))
            story.append(PageBreak())
            
            # Add screenshots if available
            if screenshots:
                story.extend(self._create_screenshot_gallery(screenshots))
                story.append(PageBreak())
            
            # Add detailed analytics
            story.extend(self._create_detailed_analytics(analytics_data))
            
            # Build PDF
            doc.build(story)
            
            logger.info(f"Candidate report generated: {filepath}")
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Error generating candidate report: {e}")
            return ""
    
    def _create_title_page(self, job_data: Dict) -> List:
        """Create title page"""
        story = []
        
        # Title
        title = Paragraph(f"AI Interview System - Final Report", self.title_style)
        story.append(title)
        story.append(Spacer(1, 30))
        
        # Job information
        job_title = Paragraph(f"Position: {job_data['title']}", self.subtitle_style)
        story.append(job_title)
        story.append(Spacer(1, 20))
        
        # Report metadata
        metadata = [
            f"Report Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
            f"Total Candidates Analyzed: {job_data.get('total_candidates', 'N/A')}",
            f"Top Candidates Selected: {job_data.get('top_candidates_count', 'N/A')}",
            f"Analysis Duration: {job_data.get('analysis_duration', 'N/A')}"
        ]
        
        for item in metadata:
            story.append(Paragraph(item, self.body_style))
            story.append(Spacer(1, 6))
        
        story.append(Spacer(1, 40))
        
        # Company information
        company_info = [
            "AI Interview System",
            "Advanced Recruitment Analytics",
            "Powered by AI & Computer Vision"
        ]
        
        for item in company_info:
            story.append(Paragraph(item, self.body_style))
            story.append(Spacer(1, 6))
        
        return story
    
    def _create_executive_summary(self, job_data: Dict, top_candidates: List[Dict]) -> List:
        """Create executive summary section"""
        story = []
        
        # Section title
        title = Paragraph("Executive Summary", self.subtitle_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Determine candidate count and text
        candidate_count = len(top_candidates)
        candidate_text = "candidate" if candidate_count == 1 else f"{candidate_count} candidates"
        top_text = "the top candidate" if candidate_count == 1 else f"the top {min(3, candidate_count)} candidates"
        
        # Summary content
        summary_content = [
            f"This report presents the results of our AI-powered interview analysis for the {job_data['title']} position.",
            f"From {job_data.get('total_candidates', 'multiple')} candidates, we have identified {top_text} based on comprehensive evaluation criteria including technical skills, behavioral assessment, and real-time analytics."
        ]
        
        for content in summary_content:
            story.append(Paragraph(content, self.body_style))
            story.append(Spacer(1, 12))
        
        # Top candidates overview
        story.append(Paragraph(f"Top {candidate_count} Candidate{'s' if candidate_count > 1 else ''}:", self.section_style))
        story.append(Spacer(1, 10))
        
        for i, candidate in enumerate(top_candidates, 1):
            candidate_summary = f"{i}. {candidate['name']} - Score: {candidate.get('overall_score', 'N/A'):.2f}"
            story.append(Paragraph(candidate_summary, self.body_style))
            story.append(Spacer(1, 6))
        
        return story
    
    def _create_candidate_analysis(self, top_candidates: List[Dict], interview_analytics: Dict) -> List:
        """Create detailed candidate analysis section"""
        story = []
        
        # Section title
        title = Paragraph("Detailed Candidate Analysis", self.subtitle_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        for i, candidate in enumerate(top_candidates, 1):
            # Candidate header
            candidate_title = Paragraph(f"Candidate #{i}: {candidate['name']}", self.section_style)
            story.append(candidate_title)
            story.append(Spacer(1, 10))
            
            # Candidate information table
            candidate_data = [
                ['Metric', 'Score', 'Details'],
                ['Overall Score', f"{candidate.get('overall_score', 0):.2f}", 'Combined assessment score'],
                ['Technical Score', f"{candidate.get('technical_score', 0):.2f}", 'Technical skills evaluation'],
                ['Communication Score', f"{candidate.get('communication_score', 0):.2f}", 'Communication effectiveness'],
                ['Confidence Score', f"{candidate.get('confidence_score', 0):.2f}", 'Confidence during interview'],
                ['Attention Score', f"{candidate.get('attention_score', 0):.2f}", 'Engagement and attention'],
                ['Experience Years', f"{candidate.get('experience_years', 'N/A')}", 'Years of relevant experience']
            ]
            
            table = Table(candidate_data, colWidths=[2*inch, 1*inch, 3*inch])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(table)
            story.append(Spacer(1, 15))
            
            # Strengths and weaknesses
            if candidate.get('strengths'):
                story.append(Paragraph("Key Strengths:", self.section_style))
                for strength in candidate['strengths']:
                    story.append(Paragraph(f"• {strength}", self.body_style))
                story.append(Spacer(1, 10))
            
            if candidate.get('weaknesses'):
                story.append(Paragraph("Areas for Improvement:", self.section_style))
                for weakness in candidate['weaknesses']:
                    story.append(Paragraph(f"• {weakness}", self.highlight_style))
                story.append(Spacer(1, 10))
            
            # Recommendations
            if candidate.get('recommendations'):
                story.append(Paragraph("Recommendations:", self.section_style))
                story.append(Paragraph(candidate['recommendations'], self.body_style))
            
            story.append(Spacer(1, 20))
        
        return story
    
    def _create_interview_analytics(self, interview_analytics: Dict) -> List:
        """Create interview analytics section"""
        story = []
        
        # Section title
        title = Paragraph("Interview Analytics Overview", self.subtitle_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Analytics summary
        analytics_data = [
            ['Metric', 'Average Score', 'Description'],
            ['Eye Tracking', f"{interview_analytics.get('avg_attention', 0):.2f}", 'Attention and engagement analysis'],
            ['Confidence Detection', f"{interview_analytics.get('avg_confidence', 0):.2f}", 'Confidence level assessment'],
            ['Confusion Detection', f"{interview_analytics.get('avg_confusion', 0):.2f}", 'Confusion indicators'],
            ['Lie Detection', f"{interview_analytics.get('avg_deception', 0):.2f}", 'Deception analysis'],
            ['Emotion Recognition', f"{interview_analytics.get('avg_emotion_stability', 0):.2f}", 'Emotional stability'],
            ['Response Time', f"{interview_analytics.get('avg_response_time', 0):.2f}s", 'Average response time']
        ]
        
        table = Table(analytics_data, colWidths=[2*inch, 1*inch, 3*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(table)
        story.append(Spacer(1, 20))
        
        # Additional insights
        if interview_analytics.get('insights'):
            story.append(Paragraph("Key Insights:", self.section_style))
            for insight in interview_analytics['insights']:
                story.append(Paragraph(f"• {insight}", self.body_style))
                story.append(Spacer(1, 6))
        
        return story
    
    def _create_recommendations(self, top_candidates: List[Dict], job_data: Dict) -> List:
        """Create recommendations section"""
        story = []
        
        # Section title
        title = Paragraph("Final Recommendations", self.subtitle_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Determine candidate count
        candidate_count = len(top_candidates)
        
        # Primary recommendation
        if top_candidates:
            top_candidate = top_candidates[0]
            story.append(Paragraph("Primary Recommendation:", self.section_style))
            story.append(Paragraph(f"<b>{top_candidate['name']}</b> - {top_candidate.get('recommendations', 'Strong overall performance')}", self.body_style))
            story.append(Spacer(1, 15))
        
        # Alternative recommendations (only if multiple candidates)
        if candidate_count > 1:
            story.append(Paragraph("Alternative Candidates:", self.section_style))
            for i, candidate in enumerate(top_candidates[1:], 2):
                story.append(Paragraph(f"{i}. <b>{candidate['name']}</b> - {candidate.get('recommendations', 'Good performance')}", self.body_style))
                story.append(Spacer(1, 6))
        
        story.append(Spacer(1, 20))
        
        # Next steps
        story.append(Paragraph("Recommended Next Steps:", self.section_style))
        next_steps = [
            f"Schedule follow-up interview{'s' if candidate_count > 1 else ''} with selected candidate{'s' if candidate_count > 1 else ''}",
            "Conduct reference checks for selected candidate(s)",
            "Prepare offer letter(s) for final selection(s)",
            "Provide feedback to all interviewed candidates",
            "Document lessons learned for future hiring processes"
        ]
        
        for step in next_steps:
            story.append(Paragraph(f"• {step}", self.body_style))
            story.append(Spacer(1, 6))
        
        return story
    
    def _create_candidate_overview(self, candidate_data: Dict) -> List:
        """Create candidate overview section"""
        story = []
        
        # Candidate name
        title = Paragraph(f"Candidate Report: {candidate_data['name']}", self.title_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Basic information
        story.append(Paragraph("Personal Information:", self.section_style))
        basic_info = [
            f"Name: {candidate_data['name']}",
            f"Email: {candidate_data.get('email', 'N/A')}",
            f"Phone: {candidate_data.get('phone', 'N/A')}",
            f"Experience: {candidate_data.get('experience_years', 'N/A')} years",
            f"Education: {candidate_data.get('education', 'N/A')}"
        ]
        
        for info in basic_info:
            story.append(Paragraph(info, self.body_style))
            story.append(Spacer(1, 6))
        
        story.append(Spacer(1, 15))
        
        # Skills
        if candidate_data.get('skills'):
            story.append(Paragraph("Technical Skills:", self.section_style))
            for skill in candidate_data['skills']:
                story.append(Paragraph(f"• {skill}", self.body_style))
                story.append(Spacer(1, 3))
        
        return story
    
    def _create_interview_performance(self, interview_data: Dict, analytics_data: Dict) -> List:
        """Create interview performance section"""
        story = []
        
        # Section title
        title = Paragraph("Interview Performance Analysis", self.section_style)
        story.append(title)
        story.append(Spacer(1, 15))
        
        # Performance metrics
        performance_data = [
            ['Metric', 'Score', 'Analysis'],
            ['Overall Performance', f"{analytics_data.get('overall_score', 0):.2f}", 'Combined assessment'],
            ['Technical Knowledge', f"{analytics_data.get('technical_score', 0):.2f}", 'Technical skills evaluation'],
            ['Communication Skills', f"{analytics_data.get('communication_score', 0):.2f}", 'Communication effectiveness'],
            ['Problem Solving', f"{analytics_data.get('problem_solving_score', 0):.2f}", 'Problem-solving ability'],
            ['Confidence Level', f"{analytics_data.get('confidence_score', 0):.2f}", 'Confidence during interview'],
            ['Attention & Engagement', f"{analytics_data.get('attention_score', 0):.2f}", 'Engagement level']
        ]
        
        table = Table(performance_data, colWidths=[2*inch, 1*inch, 3*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(table)
        
        return story
    
    def _create_screenshot_gallery(self, screenshots: List[str]) -> List:
        """Create screenshot gallery section"""
        story = []
        
        # Section title
        title = Paragraph("Interview Screenshots", self.section_style)
        story.append(title)
        story.append(Spacer(1, 15))
        
        # Add screenshots
        for i, screenshot_path in enumerate(screenshots, 1):
            if os.path.exists(screenshot_path):
                try:
                    img = Image(screenshot_path, width=4*inch, height=3*inch)
                    story.append(img)
                    story.append(Spacer(1, 10))
                    story.append(Paragraph(f"Screenshot {i}", self.body_style))
                    story.append(Spacer(1, 15))
                except Exception as e:
                    logger.error(f"Error adding screenshot {screenshot_path}: {e}")
        
        return story
    
    def _create_detailed_analytics(self, analytics_data: Dict) -> List:
        """Create detailed analytics section"""
        story = []
        
        # Section title
        title = Paragraph("Detailed Analytics", self.section_style)
        story.append(title)
        story.append(Spacer(1, 15))
        
        # Behavioral analysis
        if analytics_data.get('behavioral_analysis'):
            story.append(Paragraph("Behavioral Analysis:", self.section_style))
            for behavior, score in analytics_data['behavioral_analysis'].items():
                story.append(Paragraph(f"• {behavior}: {score:.2f}", self.body_style))
                story.append(Spacer(1, 3))
            story.append(Spacer(1, 10))
        
        # Technical assessment
        if analytics_data.get('technical_assessment'):
            story.append(Paragraph("Technical Assessment:", self.section_style))
            for skill, score in analytics_data['technical_assessment'].items():
                story.append(Paragraph(f"• {skill}: {score:.2f}", self.body_style))
                story.append(Spacer(1, 3))
        
        return story 