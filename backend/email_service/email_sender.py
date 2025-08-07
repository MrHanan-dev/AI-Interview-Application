import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import Dict, Any, Optional
import asyncio
from datetime import datetime
import jinja2
from pathlib import Path

class EmailSender:
    def __init__(self):
        self.smtp_server = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("EMAIL_SMTP_PORT", "587"))
        self.email_username = os.getenv("EMAIL_USERNAME")
        self.email_password = os.getenv("EMAIL_PASSWORD")
        self.from_email = os.getenv("FROM_EMAIL", self.email_username)
        
        # Initialize Jinja2 template engine
        template_dir = Path(__file__).parent / "templates"
        self.jinja_env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(str(template_dir)),
            autoescape=jinja2.select_autoescape(['html', 'xml'])
        )
    
    async def send_interview_invitation(self, email_data: Dict[str, Any]) -> Dict[str, Any]:
        """Send interview invitation email"""
        try:
            subject = f"Interview Invitation - {email_data['job_title']}"
            
            # Load and render template
            template = self.jinja_env.get_template("interview_invitation.html")
            html_content = template.render(**email_data)
            
            # Send email
            success = await self._send_email(
                to_email=email_data['candidate_email'],
                subject=subject,
                html_content=html_content
            )
            
            return {
                "success": success,
                "message": "Interview invitation sent successfully" if success else "Failed to send invitation"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error sending invitation: {str(e)}"
            }
    
    async def send_interview_reminder(self, email_data: Dict[str, Any]) -> Dict[str, Any]:
        """Send interview reminder email"""
        try:
            subject = f"Reminder: Your Interview - {email_data['job_title']}"
            
            # Load and render template
            template = self.jinja_env.get_template("interview_reminder.html")
            html_content = template.render(**email_data)
            
            # Send email
            success = await self._send_email(
                to_email=email_data['candidate_email'],
                subject=subject,
                html_content=html_content
            )
            
            return {
                "success": success,
                "message": "Interview reminder sent successfully" if success else "Failed to send reminder"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error sending reminder: {str(e)}"
            }
    
    async def send_interview_results(self, email_data: Dict[str, Any]) -> Dict[str, Any]:
        """Send interview results email"""
        try:
            subject = f"Your Interview Results - {email_data['job_title']}"
            
            # Load and render template
            template = self.jinja_env.get_template("interview_results.html")
            html_content = template.render(**email_data)
            
            # Send email
            success = await self._send_email(
                to_email=email_data['candidate_email'],
                subject=subject,
                html_content=html_content
            )
            
            return {
                "success": success,
                "message": "Interview results sent successfully" if success else "Failed to send results"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error sending results: {str(e)}"
            }
    
    async def send_follow_up_email(self, email_data: Dict[str, Any]) -> Dict[str, Any]:
        """Send follow-up email after interview"""
        try:
            subject = f"Thank You for Your Interview - {email_data['job_title']}"
            
            # Load and render template
            template = self.jinja_env.get_template("follow_up.html")
            html_content = template.render(**email_data)
            
            # Send email
            success = await self._send_email(
                to_email=email_data['candidate_email'],
                subject=subject,
                html_content=html_content
            )
            
            return {
                "success": success,
                "message": "Follow-up email sent successfully" if success else "Failed to send follow-up"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error sending follow-up: {str(e)}"
            }
    
    async def _send_email(self, to_email: str, subject: str, html_content: str, 
                         text_content: Optional[str] = None) -> bool:
        """Send email using SMTP"""
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.from_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add text content if provided
            if text_content:
                text_part = MIMEText(text_content, 'plain')
                msg.attach(text_part)
            
            # Add HTML content
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_username, self.email_password)
                server.send_message(msg)
            
            return True
            
        except Exception as e:
            print(f"Error sending email: {str(e)}")
            return False
    
    async def send_bulk_emails(self, email_list: list) -> Dict[str, Any]:
        """Send bulk emails"""
        results = []
        successful = 0
        failed = 0
        
        for email_data in email_list:
            try:
                result = await self.send_interview_invitation(email_data)
                results.append(result)
                
                if result["success"]:
                    successful += 1
                else:
                    failed += 1
                    
            except Exception as e:
                results.append({
                    "success": False,
                    "message": f"Error: {str(e)}"
                })
                failed += 1
        
        return {
            "total": len(email_list),
            "successful": successful,
            "failed": failed,
            "results": results
        } 