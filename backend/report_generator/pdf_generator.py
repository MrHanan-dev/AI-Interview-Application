import os
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
import asyncio
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import numpy as np
from io import BytesIO

class PDFGenerator:
    def __init__(self):
        self.reports_dir = Path("reports")
        self.reports_dir.mkdir(exist_ok=True)
        
        # Initialize styles
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        )
        
        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceAfter=12,
            spaceBefore=12,
            textColor=colors.darkblue
        )
        
        self.body_style = ParagraphStyle(
            'CustomBody',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=6
        )
    
    async def generate_interview_report(self, report_data: Dict[str, Any], 
                                      include_screenshots: bool = True,
                                      include_analytics: bool = True) -> str:
        """Generate comprehensive interview report"""
        try:
            # Create PDF document
            filename = f"interview_report_{report_data['interview_id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = self.reports_dir / filename
            
            doc = SimpleDocTemplate(
                str(filepath),
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )
            
            # Build story (content)
            story = []
            
            # Title
            story.append(Paragraph("AI Interview Report", self.title_style))
            story.append(Spacer(1, 20))
            
            # Candidate Information
            story.append(Paragraph("Candidate Information", self.heading_style))
            candidate_info = [
                ["Name:", report_data['candidate']['name']],
                ["Email:", report_data['candidate']['email']],
                ["Skills:", report_data['candidate']['skills']]
            ]
            candidate_table = Table(candidate_info, colWidths=[1.5*inch, 4*inch])
            candidate_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(candidate_table)
            story.append(Spacer(1, 20))
            
            # Job Information
            story.append(Paragraph("Job Information", self.heading_style))
            job_info = [
                ["Position:", report_data['job']['title']],
                ["Description:", report_data['job']['description'][:100] + "..." if len(report_data['job']['description']) > 100 else report_data['job']['description']],
                ["Requirements:", report_data['job']['requirements']]
            ]
            job_table = Table(job_info, colWidths=[1.5*inch, 4*inch])
            job_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(job_table)
            story.append(Spacer(1, 20))
            
            # Interview Summary
            story.append(Paragraph("Interview Summary", self.heading_style))
            interview_summary = [
                ["Interview Type:", report_data['interview']['type']],
                ["Start Time:", report_data['interview']['start_time'].strftime('%Y-%m-%d %H:%M:%S')],
                ["End Time:", report_data['interview']['end_time'].strftime('%Y-%m-%d %H:%M:%S')],
                ["Duration:", f"{report_data['interview']['duration']:.1f} minutes"],
                ["Total Questions:", str(report_data['analytics']['total_questions'])]
            ]
            summary_table = Table(interview_summary, colWidths=[1.5*inch, 4*inch])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(summary_table)
            story.append(Spacer(1, 20))
            
            # Analytics (if enabled)
            if include_analytics and report_data['analytics']['confidence_scores']:
                story.append(Paragraph("Performance Analytics", self.heading_style))
                
                # Create analytics chart
                chart_path = await self._create_analytics_chart(report_data['analytics'])
                if chart_path:
                    story.append(Image(str(chart_path), width=6*inch, height=4*inch))
                    story.append(Spacer(1, 20))
                
                # Analytics summary
                avg_confidence = sum(report_data['analytics']['confidence_scores']) / len(report_data['analytics']['confidence_scores'])
                story.append(Paragraph(f"Average Confidence Score: {avg_confidence:.1f}%", self.body_style))
                story.append(Paragraph(f"Average Response Time: {report_data['analytics']['average_response_time']:.1f} seconds", self.body_style))
                story.append(Spacer(1, 20))
            
            # Question Responses
            story.append(Paragraph("Question Responses", self.heading_style))
            
            for i, response in enumerate(report_data['responses'], 1):
                story.append(Paragraph(f"Question {i}", self.heading_style))
                story.append(Paragraph(f"Response: {response['response_text']}", self.body_style))
                
                if response['ai_analysis']:
                    ai_score = response['ai_analysis'].get('score', 0) * 100
                    story.append(Paragraph(f"AI Score: {ai_score:.1f}%", self.body_style))
                
                if response['vision_analysis']:
                    vision_data = response['vision_analysis']
                    confidence = vision_data.get('confidence', 0)
                    emotion = vision_data.get('emotion', 'neutral')
                    story.append(Paragraph(f"Confidence: {confidence:.1f}%, Emotion: {emotion}", self.body_style))
                
                story.append(Spacer(1, 12))
            
            # Build PDF
            doc.build(story)
            
            return str(filepath)
            
        except Exception as e:
            print(f"Error generating interview report: {str(e)}")
            raise
    
    async def generate_candidate_summary(self, summary_data: Dict[str, Any]) -> str:
        """Generate candidate summary report"""
        try:
            # Create PDF document
            filename = f"candidate_summary_{summary_data['candidate']['id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = self.reports_dir / filename
            
            doc = SimpleDocTemplate(
                str(filepath),
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )
            
            # Build story
            story = []
            
            # Title
            story.append(Paragraph("Candidate Summary Report", self.title_style))
            story.append(Spacer(1, 20))
            
            # Candidate Information
            story.append(Paragraph("Candidate Information", self.heading_style))
            candidate_info = [
                ["Name:", summary_data['candidate']['name']],
                ["Email:", summary_data['candidate']['email']],
                ["Skills:", summary_data['candidate']['skills']]
            ]
            candidate_table = Table(candidate_info, colWidths=[1.5*inch, 4*inch])
            candidate_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(candidate_table)
            story.append(Spacer(1, 20))
            
            # Overall Metrics
            story.append(Paragraph("Overall Performance", self.heading_style))
            metrics_info = [
                ["Total Interviews:", str(summary_data['overall_metrics']['total_interviews'])],
                ["Average Score:", f"{summary_data['overall_metrics']['average_score']:.1f}%"],
                ["Best Performance:", f"{summary_data['overall_metrics']['best_performance']:.1f}%"],
                ["Improvement Trend:", summary_data['overall_metrics']['improvement_trend'].title()]
            ]
            metrics_table = Table(metrics_info, colWidths=[1.5*inch, 4*inch])
            metrics_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(metrics_table)
            story.append(Spacer(1, 20))
            
            # Interview History
            story.append(Paragraph("Interview History", self.heading_style))
            
            if summary_data['interviews']:
                # Create interview history table
                interview_headers = ["Date", "Job Title", "Type", "Score", "Duration"]
                interview_data = [interview_headers]
                
                for interview in summary_data['interviews']:
                    interview_data.append([
                        interview['date'].strftime('%Y-%m-%d'),
                        interview['job_title'],
                        interview['interview_type'],
                        f"{interview['score']:.1f}%",
                        f"{interview['duration']:.1f} min"
                    ])
                
                interview_table = Table(interview_data, colWidths=[1*inch, 2*inch, 1*inch, 1*inch, 1*inch])
                interview_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(interview_table)
            
            # Build PDF
            doc.build(story)
            
            return str(filepath)
            
        except Exception as e:
            print(f"Error generating candidate summary: {str(e)}")
            raise
    
    async def generate_job_report(self, job_report_data: Dict[str, Any], 
                                 include_candidate_comparisons: bool = True) -> str:
        """Generate job position report"""
        try:
            # Create PDF document
            filename = f"job_report_{job_report_data['job']['id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = self.reports_dir / filename
            
            doc = SimpleDocTemplate(
                str(filepath),
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )
            
            # Build story
            story = []
            
            # Title
            story.append(Paragraph("Job Position Report", self.title_style))
            story.append(Spacer(1, 20))
            
            # Job Information
            story.append(Paragraph("Position Information", self.heading_style))
            job_info = [
                ["Position:", job_report_data['job']['title']],
                ["Description:", job_report_data['job']['description'][:100] + "..." if len(job_report_data['job']['description']) > 100 else job_report_data['job']['description']],
                ["Requirements:", job_report_data['job']['requirements']]
            ]
            job_table = Table(job_info, colWidths=[1.5*inch, 4*inch])
            job_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(job_table)
            story.append(Spacer(1, 20))
            
            # Overall Metrics
            story.append(Paragraph("Position Metrics", self.heading_style))
            metrics_info = [
                ["Total Candidates:", str(job_report_data['overall_metrics']['total_candidates'])],
                ["Average Score:", f"{job_report_data['overall_metrics']['average_score']:.1f}%"],
                ["Top Performers:", str(job_report_data['overall_metrics']['top_performers'])],
                ["Success Rate:", f"{job_report_data['overall_metrics']['success_rate']:.1f}%"]
            ]
            metrics_table = Table(metrics_info, colWidths=[1.5*inch, 4*inch])
            metrics_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(metrics_table)
            story.append(Spacer(1, 20))
            
            # Candidate Rankings
            if include_candidate_comparisons and job_report_data['candidates']:
                story.append(Paragraph("Candidate Rankings", self.heading_style))
                
                # Create candidate comparison table
                candidate_headers = ["Rank", "Name", "Email", "Score", "Duration", "Questions"]
                candidate_data = [candidate_headers]
                
                for i, candidate in enumerate(job_report_data['candidates'], 1):
                    candidate_data.append([
                        str(i),
                        candidate['candidate_name'],
                        candidate['candidate_email'],
                        f"{candidate['score']:.1f}%",
                        f"{candidate['duration']:.1f} min",
                        str(candidate['total_questions'])
                    ])
                
                candidate_table = Table(candidate_data, colWidths=[0.5*inch, 1.5*inch, 2*inch, 1*inch, 1*inch, 1*inch])
                candidate_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(candidate_table)
            
            # Build PDF
            doc.build(story)
            
            return str(filepath)
            
        except Exception as e:
            print(f"Error generating job report: {str(e)}")
            raise
    
    async def _create_analytics_chart(self, analytics_data: Dict[str, Any]) -> Optional[str]:
        """Create analytics chart for the report"""
        try:
            if not analytics_data['confidence_scores']:
                return None
            
            # Create figure
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            
            # Confidence scores over time
            ax1.plot(range(len(analytics_data['confidence_scores'])), analytics_data['confidence_scores'], 'b-', linewidth=2)
            ax1.set_title('Confidence Scores Over Time')
            ax1.set_xlabel('Question Number')
            ax1.set_ylabel('Confidence Score (%)')
            ax1.grid(True, alpha=0.3)
            
            # Emotion distribution
            emotion_counts = {}
            for emotion in analytics_data['emotion_analysis']:
                emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
            
            if emotion_counts:
                emotions = list(emotion_counts.keys())
                counts = list(emotion_counts.values())
                ax2.bar(emotions, counts, color=['lightblue', 'lightgreen', 'lightcoral', 'lightyellow', 'lightpink'])
                ax2.set_title('Emotion Distribution')
                ax2.set_xlabel('Emotion')
                ax2.set_ylabel('Count')
            
            plt.tight_layout()
            
            # Save chart
            chart_path = self.reports_dir / f"analytics_chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(str(chart_path), dpi=300, bbox_inches='tight')
            plt.close()
            
            return str(chart_path)
            
        except Exception as e:
            print(f"Error creating analytics chart: {str(e)}")
            return None 