import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Dict, Optional
import logging
from datetime import datetime
import os
from jinja2 import Template
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmailManager:
    def __init__(self, smtp_server: str, smtp_port: int, username: str, password: str):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        
        # Email templates
        self.templates = {
            "interview_invitation": self._get_interview_invitation_template(),
            "interview_reminder": self._get_interview_reminder_template(),
            "interview_confirmation": self._get_interview_confirmation_template(),
            "rejection": self._get_rejection_template(),
            "acceptance": self._get_acceptance_template()
        }
        
        logger.info("Email Manager initialized successfully")
    
    def send_interview_invitation(self, candidate_data: Dict, interview_link: str, 
                                 scheduled_time: str, job_title: str) -> bool:
        """Send interview invitation to a candidate"""
        try:
            # Prepare email content
            subject = f"Interview Invitation - {job_title} Position"
            
            # Personalize template
            template = Template(self.templates["interview_invitation"])
            html_content = template.render(
                candidate_name=candidate_data.get("name", "Candidate"),
                job_title=job_title,
                interview_link=interview_link,
                scheduled_time=scheduled_time,
                company_name="AI Interview System",
                hr_email="hr@company.com"
            )
            
            # Send email
            success = self._send_email(
                to_email=candidate_data.get("email"),
                subject=subject,
                html_content=html_content
            )
            
            if success:
                logger.info(f"Interview invitation sent to {candidate_data.get('email')}")
            else:
                logger.error(f"Failed to send interview invitation to {candidate_data.get('email')}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error sending interview invitation: {e}")
            return False
    
    def send_bulk_interview_invitations(self, candidates: List[Dict], 
                                      interview_links: List[str], 
                                      scheduled_times: List[str], 
                                      job_title: str) -> Dict:
        """Send interview invitations to multiple candidates"""
        results = {
            "total_sent": 0,
            "total_failed": 0,
            "successful_emails": [],
            "failed_emails": []
        }
        
        for i, candidate in enumerate(candidates):
            try:
                interview_link = interview_links[i] if i < len(interview_links) else interview_links[0]
                scheduled_time = scheduled_times[i] if i < len(scheduled_times) else scheduled_times[0]
                
                success = self.send_interview_invitation(
                    candidate_data=candidate,
                    interview_link=interview_link,
                    scheduled_time=scheduled_time,
                    job_title=job_title
                )
                
                if success:
                    results["total_sent"] += 1
                    results["successful_emails"].append(candidate.get("email"))
                else:
                    results["total_failed"] += 1
                    results["failed_emails"].append(candidate.get("email"))
                    
            except Exception as e:
                logger.error(f"Error processing candidate {candidate.get('email')}: {e}")
                results["total_failed"] += 1
                results["failed_emails"].append(candidate.get("email"))
        
        logger.info(f"Bulk email sending complete: {results['total_sent']} sent, {results['total_failed']} failed")
        return results
    
    def send_interview_reminder(self, candidate_data: Dict, interview_link: str, 
                               scheduled_time: str, job_title: str) -> bool:
        """Send interview reminder to a candidate"""
        try:
            subject = f"Interview Reminder - {job_title} Position"
            
            template = Template(self.templates["interview_reminder"])
            html_content = template.render(
                candidate_name=candidate_data.get("name", "Candidate"),
                job_title=job_title,
                interview_link=interview_link,
                scheduled_time=scheduled_time,
                company_name="AI Interview System"
            )
            
            success = self._send_email(
                to_email=candidate_data.get("email"),
                subject=subject,
                html_content=html_content
            )
            
            if success:
                logger.info(f"Interview reminder sent to {candidate_data.get('email')}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error sending interview reminder: {e}")
            return False
    
    def send_interview_confirmation(self, candidate_data: Dict, interview_link: str, 
                                  scheduled_time: str, job_title: str) -> bool:
        """Send interview confirmation to a candidate"""
        try:
            subject = f"Interview Confirmation - {job_title} Position"
            
            template = Template(self.templates["interview_confirmation"])
            html_content = template.render(
                candidate_name=candidate_data.get("name", "Candidate"),
                job_title=job_title,
                interview_link=interview_link,
                scheduled_time=scheduled_time,
                company_name="AI Interview System"
            )
            
            success = self._send_email(
                to_email=candidate_data.get("email"),
                subject=subject,
                html_content=html_content
            )
            
            if success:
                logger.info(f"Interview confirmation sent to {candidate_data.get('email')}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error sending interview confirmation: {e}")
            return False
    
    def send_rejection_email(self, candidate_data: Dict, job_title: str, 
                           feedback: str = None) -> bool:
        """Send rejection email to a candidate"""
        try:
            subject = f"Application Update - {job_title} Position"
            
            template = Template(self.templates["rejection"])
            html_content = template.render(
                candidate_name=candidate_data.get("name", "Candidate"),
                job_title=job_title,
                feedback=feedback or "We appreciate your interest in the position.",
                company_name="AI Interview System"
            )
            
            success = self._send_email(
                to_email=candidate_data.get("email"),
                subject=subject,
                html_content=html_content
            )
            
            if success:
                logger.info(f"Rejection email sent to {candidate_data.get('email')}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error sending rejection email: {e}")
            return False
    
    def send_acceptance_email(self, candidate_data: Dict, job_title: str, 
                            next_steps: str = None) -> bool:
        """Send acceptance email to a candidate"""
        try:
            subject = f"Congratulations - {job_title} Position"
            
            template = Template(self.templates["acceptance"])
            html_content = template.render(
                candidate_name=candidate_data.get("name", "Candidate"),
                job_title=job_title,
                next_steps=next_steps or "We will contact you soon with next steps.",
                company_name="AI Interview System"
            )
            
            success = self._send_email(
                to_email=candidate_data.get("email"),
                subject=subject,
                html_content=html_content
            )
            
            if success:
                logger.info(f"Acceptance email sent to {candidate_data.get('email')}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error sending acceptance email: {e}")
            return False
    
    def _send_email(self, to_email: str, subject: str, html_content: str, 
                   attachments: List[str] = None) -> bool:
        """Send email with HTML content and optional attachments"""
        try:
            # Create message
            msg = MIMEMultipart("alternative")
            msg["From"] = self.username
            msg["To"] = to_email
            msg["Subject"] = subject
            
            # Add HTML content
            html_part = MIMEText(html_content, "html")
            msg.attach(html_part)
            
            # Add attachments if provided
            if attachments:
                for attachment_path in attachments:
                    if os.path.exists(attachment_path):
                        with open(attachment_path, "rb") as attachment:
                            part = MIMEBase("application", "octet-stream")
                            part.set_payload(attachment.read())
                        
                        encoders.encode_base64(part)
                        part.add_header(
                            "Content-Disposition",
                            f"attachment; filename= {os.path.basename(attachment_path)}"
                        )
                        msg.attach(part)
            
            # Send email
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port, context=context) as server:
                server.login(self.username, self.password)
                server.send_message(msg)
            
            return True
            
        except Exception as e:
            logger.error(f"Error sending email to {to_email}: {e}")
            return False
    
    def _get_interview_invitation_template(self) -> str:
        """Get interview invitation email template"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Interview Invitation</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background-color: #007bff; color: white; padding: 20px; text-align: center; }
                .content { padding: 20px; background-color: #f8f9fa; }
                .button { display: inline-block; padding: 12px 24px; background-color: #007bff; color: white; text-decoration: none; border-radius: 5px; margin: 20px 0; }
                .footer { text-align: center; padding: 20px; color: #666; font-size: 12px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Interview Invitation</h1>
                </div>
                <div class="content">
                    <p>Dear {{ candidate_name }},</p>
                    
                    <p>We are pleased to invite you for an interview for the <strong>{{ job_title }}</strong> position at {{ company_name }}.</p>
                    
                    <p><strong>Interview Details:</strong></p>
                    <ul>
                        <li><strong>Date & Time:</strong> {{ scheduled_time }}</li>
                        <li><strong>Format:</strong> Video Interview (AI-powered)</li>
                        <li><strong>Duration:</strong> Approximately 30-45 minutes</li>
                    </ul>
                    
                    <p><strong>Interview Link:</strong><br>
                    <a href="{{ interview_link }}" class="button">Join Interview</a></p>
                    
                    <p><strong>What to Expect:</strong></p>
                    <ul>
                        <li>Technical questions related to the position</li>
                        <li>Behavioral questions about your experience</li>
                        <li>Problem-solving scenarios</li>
                        <li>Real-time AI analysis of your responses</li>
                    </ul>
                    
                    <p><strong>Preparation Tips:</strong></p>
                    <ul>
                        <li>Ensure you have a stable internet connection</li>
                        <li>Test your camera and microphone beforehand</li>
                        <li>Find a quiet, well-lit environment</li>
                        <li>Have your resume and portfolio ready for reference</li>
                    </ul>
                    
                    <p>If you have any questions or need to reschedule, please contact us at {{ hr_email }}.</p>
                    
                    <p>We look forward to meeting you!</p>
                    
                    <p>Best regards,<br>
                    The {{ company_name }} Team</p>
                </div>
                <div class="footer">
                    <p>This is an automated message. Please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _get_interview_reminder_template(self) -> str:
        """Get interview reminder email template"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Interview Reminder</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background-color: #ffc107; color: #333; padding: 20px; text-align: center; }
                .content { padding: 20px; background-color: #f8f9fa; }
                .button { display: inline-block; padding: 12px 24px; background-color: #007bff; color: white; text-decoration: none; border-radius: 5px; margin: 20px 0; }
                .footer { text-align: center; padding: 20px; color: #666; font-size: 12px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Interview Reminder</h1>
                </div>
                <div class="content">
                    <p>Dear {{ candidate_name }},</p>
                    
                    <p>This is a friendly reminder about your upcoming interview for the <strong>{{ job_title }}</strong> position.</p>
                    
                    <p><strong>Interview Details:</strong></p>
                    <ul>
                        <li><strong>Date & Time:</strong> {{ scheduled_time }}</li>
                        <li><strong>Format:</strong> Video Interview (AI-powered)</li>
                    </ul>
                    
                    <p><strong>Interview Link:</strong><br>
                    <a href="{{ interview_link }}" class="button">Join Interview</a></p>
                    
                    <p>Please ensure you're ready 5 minutes before the scheduled time.</p>
                    
                    <p>Good luck with your interview!</p>
                    
                    <p>Best regards,<br>
                    The {{ company_name }} Team</p>
                </div>
                <div class="footer">
                    <p>This is an automated message. Please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _get_interview_confirmation_template(self) -> str:
        """Get interview confirmation email template"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Interview Confirmation</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background-color: #28a745; color: white; padding: 20px; text-align: center; }
                .content { padding: 20px; background-color: #f8f9fa; }
                .button { display: inline-block; padding: 12px 24px; background-color: #007bff; color: white; text-decoration: none; border-radius: 5px; margin: 20px 0; }
                .footer { text-align: center; padding: 20px; color: #666; font-size: 12px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Interview Confirmed</h1>
                </div>
                <div class="content">
                    <p>Dear {{ candidate_name }},</p>
                    
                    <p>Your interview for the <strong>{{ job_title }}</strong> position has been confirmed.</p>
                    
                    <p><strong>Interview Details:</strong></p>
                    <ul>
                        <li><strong>Date & Time:</strong> {{ scheduled_time }}</li>
                        <li><strong>Format:</strong> Video Interview (AI-powered)</li>
                    </ul>
                    
                    <p><strong>Interview Link:</strong><br>
                    <a href="{{ interview_link }}" class="button">Join Interview</a></p>
                    
                    <p>We look forward to meeting you!</p>
                    
                    <p>Best regards,<br>
                    The {{ company_name }} Team</p>
                </div>
                <div class="footer">
                    <p>This is an automated message. Please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _get_rejection_template(self) -> str:
        """Get rejection email template"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Application Update</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background-color: #dc3545; color: white; padding: 20px; text-align: center; }
                .content { padding: 20px; background-color: #f8f9fa; }
                .footer { text-align: center; padding: 20px; color: #666; font-size: 12px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Application Update</h1>
                </div>
                <div class="content">
                    <p>Dear {{ candidate_name }},</p>
                    
                    <p>Thank you for your interest in the <strong>{{ job_title }}</strong> position at {{ company_name }}.</p>
                    
                    <p>After careful consideration of your application and interview performance, we regret to inform you that we have decided to move forward with other candidates who more closely match our current needs.</p>
                    
                    <p>{{ feedback }}</p>
                    
                    <p>We appreciate the time you took to apply and interview with us. We encourage you to apply for future opportunities that match your skills and experience.</p>
                    
                    <p>We wish you the best in your future endeavors.</p>
                    
                    <p>Best regards,<br>
                    The {{ company_name }} Team</p>
                </div>
                <div class="footer">
                    <p>This is an automated message. Please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _get_acceptance_template(self) -> str:
        """Get acceptance email template"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Congratulations!</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background-color: #28a745; color: white; padding: 20px; text-align: center; }
                .content { padding: 20px; background-color: #f8f9fa; }
                .footer { text-align: center; padding: 20px; color: #666; font-size: 12px; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Congratulations!</h1>
                </div>
                <div class="content">
                    <p>Dear {{ candidate_name }},</p>
                    
                    <p>We are excited to inform you that you have been selected for the <strong>{{ job_title }}</strong> position at {{ company_name }}!</p>
                    
                    <p>Your impressive interview performance and strong alignment with our requirements made you stand out among the candidates.</p>
                    
                    <p><strong>Next Steps:</strong><br>
                    {{ next_steps }}</p>
                    
                    <p>We look forward to welcoming you to our team!</p>
                    
                    <p>Best regards,<br>
                    The {{ company_name }} Team</p>
                </div>
                <div class="footer">
                    <p>This is an automated message. Please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """ 