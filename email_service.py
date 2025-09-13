"""
Email Service Module for Agentic AI Quick Commerce
Standalone module to send reports and notifications via email
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self):
        """Initialize email service with Gmail configuration"""
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "berserkerswordman@gmail.com"
        self.sender_password = "vlfd xesb gpup zmwv"  # App password
        self.receiver_email = "mohantwo3@gmail.com"
        self.reply_to_email = "berserkerswordman@gmail.com"  # Reply-to address for confirmations
        
    def send_simple_email(self, subject, message, to_email=None):
        """
        Send a simple text email
        
        Args:
            subject (str): Email subject
            message (str): Email body content
            to_email (str, optional): Recipient email. Uses default if None
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Use default receiver if not specified
            if to_email is None:
                to_email = self.receiver_email
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body to email
            msg.attach(MIMEText(message, 'plain'))
            
            # Create secure connection and send email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                text = msg.as_string()
                server.sendmail(self.sender_email, to_email, text)
            
            logger.info(f"✅ Email sent successfully to {to_email}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to send email: {str(e)}")
            return False
    
    def send_html_email(self, subject, html_content, to_email=None, reply_to=None):
        """
        Send an HTML formatted email
        
        Args:
            subject (str): Email subject
            html_content (str): HTML content for email body
            to_email (str, optional): Recipient email. Uses default if None
            reply_to (str, optional): Reply-to email address
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Use default receiver if not specified
            if to_email is None:
                to_email = self.receiver_email
            
            # Create message
            msg = MIMEMultipart("alternative")
            msg['From'] = self.sender_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add Reply-To header if specified
            if reply_to:
                msg['Reply-To'] = reply_to
            
            # Create HTML part
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            # Create secure connection and send email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                text = msg.as_string()
                server.sendmail(self.sender_email, to_email, text)
            
            logger.info(f"✅ HTML email sent successfully to {to_email}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to send HTML email: {str(e)}")
            return False
    
    def send_report_email(self, report_data, report_type="General Report"):
        """
        Send a formatted report email with warehouse data
        
        Args:
            report_data (dict): Dictionary containing report data
            report_type (str): Type of report being sent
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            subject = f"🏢 Quick Commerce {report_type} - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            # Create HTML email content
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; text-align: center; }}
                    .content {{ padding: 20px; }}
                    .metric {{ background: #f8f9fa; border-left: 4px solid #007bff; padding: 15px; margin: 10px 0; }}
                    .metric h3 {{ margin: 0 0 10px 0; color: #007bff; }}
                    .status-good {{ color: #28a745; font-weight: bold; }}
                    .status-warning {{ color: #ffc107; font-weight: bold; }}
                    .status-critical {{ color: #dc3545; font-weight: bold; }}
                    .footer {{ background: #f8f9fa; padding: 15px; text-align: center; font-size: 12px; color: #666; }}
                    table {{ width: 100%; border-collapse: collapse; margin: 15px 0; }}
                    th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
                    th {{ background-color: #f2f2f2; }}
                </style>
            </head>
            <body>
                <div class="header">
                    <h1>🏢 Quick Commerce {report_type}</h1>
                    <p>Generated on {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}</p>
                </div>
                
                <div class="content">
                    <h2>📊 Executive Summary</h2>
            """
            
            # Add report data to HTML
            if isinstance(report_data, dict):
                for key, value in report_data.items():
                    if isinstance(value, (int, float)):
                        html_content += f"""
                        <div class="metric">
                            <h3>{key.replace('_', ' ').title()}</h3>
                            <p>{value:,}</p>
                        </div>
                        """
                    elif isinstance(value, str):
                        # Determine status color based on content
                        status_class = ""
                        if "good" in value.lower() or "high" in value.lower():
                            status_class = "status-good"
                        elif "low" in value.lower() or "warning" in value.lower():
                            status_class = "status-warning"
                        elif "critical" in value.lower() or "urgent" in value.lower():
                            status_class = "status-critical"
                        
                        html_content += f"""
                        <div class="metric">
                            <h3>{key.replace('_', ' ').title()}</h3>
                            <p class="{status_class}">{value}</p>
                        </div>
                        """
                    elif isinstance(value, list):
                        html_content += f"""
                        <div class="metric">
                            <h3>{key.replace('_', ' ').title()}</h3>
                            <ul>
                        """
                        for item in value[:10]:  # Limit to first 10 items
                            html_content += f"<li>{item}</li>"
                        if len(value) > 10:
                            html_content += f"<li><em>... and {len(value) - 10} more items</em></li>"
                        html_content += "</ul></div>"
            
            # Add footer
            html_content += f"""
                </div>
                
                <div class="footer">
                    <p>📧 Automated report from Quick Commerce AI System</p>
                    <p>⚠️ This email contains confidential business information</p>
                    <p>🕒 Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
            </body>
            </html>
            """
            
            return self.send_html_email(subject, html_content)
            
        except Exception as e:
            logger.error(f"❌ Failed to send report email: {str(e)}")
            return False
    
    def send_alert_email(self, alert_type, alert_message, severity="INFO"):
        """
        Send an alert email for urgent notifications
        
        Args:
            alert_type (str): Type of alert (e.g., "Low Stock", "System Error")
            alert_message (str): Detailed alert message
            severity (str): Alert severity level ("INFO", "WARNING", "CRITICAL")
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Set subject based on severity
            severity_emoji = {
                "INFO": "ℹ️",
                "WARNING": "⚠️",
                "CRITICAL": "🚨"
            }
            
            subject = f"{severity_emoji.get(severity, '📧')} {severity} Alert: {alert_type}"
            
            # Create HTML content with proper line breaks
            severity_color = {
                "INFO": "#17a2b8",
                "WARNING": "#ffc107",
                "CRITICAL": "#dc3545"
            }
            
            # Convert newlines to HTML line breaks for proper formatting
            formatted_message = alert_message.replace('\n', '<br>')
            
            # Add confirmation instructions to the message
            confirmation_instructions = f"""
            <hr style="margin: 20px 0; border: 1px solid #ddd;">
            <div style="background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 15px 0;">
                <h3 style="color: #2d5a2d; margin-top: 0;">📋 CONFIRMATION REQUIRED</h3>
                <p><strong>To confirm your purchase order completion, please reply to this email with:</strong></p>
                <ul style="margin: 10px 0;">
                    <li><strong>PO Number:</strong> [Your PO Number]</li>
                    <li><strong>Supplier:</strong> [Supplier Name]</li>
                    <li><strong>Expected Delivery:</strong> [Date]</li>
                    <li><strong>Status:</strong> CONFIRMED</li>
                </ul>
                <p style="font-size: 14px; color: #666;">
                    💡 <em>Simply reply to this email - no need to change the subject line. Our system will automatically track your confirmation.</em>
                </p>
            </div>
            """
            
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .alert-header {{ background: {severity_color.get(severity, '#17a2b8')}; color: white; padding: 20px; text-align: center; }}
                    .alert-content {{ padding: 20px; border-left: 5px solid {severity_color.get(severity, '#17a2b8')}; background: #f8f9fa; }}
                    .alert-message {{ background: white; padding: 15px; border-radius: 5px; white-space: pre-line; }}
                    .timestamp {{ font-size: 12px; color: #666; text-align: center; margin-top: 20px; }}
                </style>
            </head>
            <body>
                <div class="alert-header">
                    <h1>{severity_emoji.get(severity, '📧')} {severity} ALERT</h1>
                    <h2>{alert_type}</h2>
                </div>
                
                <div class="alert-content">
                    <div class="alert-message">
                        {formatted_message}
                        {confirmation_instructions}
                    </div>
                </div>
                
                <div class="timestamp">
                    Alert generated on {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}
                </div>
            </body>
            </html>
            """
            
            return self.send_html_email(subject, html_content, reply_to=self.reply_to_email)
            
        except Exception as e:
            logger.error(f"❌ Failed to send alert email: {str(e)}")
            return False
    
    def process_confirmation_reply(self, reply_content, original_alert_id=None):
        """
        Process confirmation reply from procurement team
        
        Args:
            reply_content (str): Content of the reply email
            original_alert_id (str, optional): Original alert ID for tracking
            
        Returns:
            dict: Parsed confirmation data
        """
        try:
            confirmation_data = {
                "status": "PENDING",
                "po_number": None,
                "supplier": None,
                "expected_delivery": None,
                "alert_id": original_alert_id,
                "confirmed_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "raw_content": reply_content
            }
            
            # Parse common confirmation patterns
            content_lower = reply_content.lower()
            
            # Check for confirmation status
            if "confirmed" in content_lower or "complete" in content_lower:
                confirmation_data["status"] = "CONFIRMED"
            elif "pending" in content_lower or "in progress" in content_lower:
                confirmation_data["status"] = "IN_PROGRESS"
            elif "cancelled" in content_lower or "rejected" in content_lower:
                confirmation_data["status"] = "CANCELLED"
            
            # Try to extract PO number (common patterns)
            import re
            po_patterns = [
                r"po\s*(?:number|#)?\s*:?\s*([A-Z0-9\-]+)",
                r"purchase\s*order\s*(?:number|#)?\s*:?\s*([A-Z0-9\-]+)",
                r"po\s*([A-Z0-9\-]+)"
            ]
            
            for pattern in po_patterns:
                match = re.search(pattern, content_lower)
                if match:
                    confirmation_data["po_number"] = match.group(1).upper()
                    break
            
            # Try to extract supplier name
            supplier_patterns = [
                r"supplier\s*:?\s*([A-Za-z\s&]+)(?:\n|$)",
                r"vendor\s*:?\s*([A-Za-z\s&]+)(?:\n|$)"
            ]
            
            for pattern in supplier_patterns:
                match = re.search(pattern, reply_content, re.IGNORECASE)
                if match:
                    confirmation_data["supplier"] = match.group(1).strip()
                    break
            
            # Try to extract delivery date
            date_patterns = [
                r"delivery\s*:?\s*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
                r"expected\s*:?\s*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})"
            ]
            
            for pattern in date_patterns:
                match = re.search(pattern, content_lower)
                if match:
                    confirmation_data["expected_delivery"] = match.group(1)
                    break
            
            logger.info(f"✅ Processed confirmation reply: {confirmation_data['status']}")
            return confirmation_data
            
        except Exception as e:
            logger.error(f"❌ Failed to process confirmation reply: {str(e)}")
            return {"status": "ERROR", "error": str(e)}
    
    def send_confirmation_acknowledgment(self, confirmation_data):
        """
        Send acknowledgment email for received confirmation
        
        Args:
            confirmation_data (dict): Confirmation data from reply processing
            
        Returns:
            bool: True if acknowledgment sent successfully
        """
        try:
            status = confirmation_data.get("status", "UNKNOWN")
            po_number = confirmation_data.get("po_number", "N/A")
            
            subject = f"✅ Confirmation Received: PO {po_number} - {status}"
            
            # Create acknowledgment message
            message = f"""
Thank you for your confirmation!

CONFIRMATION DETAILS:
• Status: {status}
• PO Number: {po_number}
• Supplier: {confirmation_data.get('supplier', 'Not specified')}
• Expected Delivery: {confirmation_data.get('expected_delivery', 'Not specified')}
• Confirmed At: {confirmation_data.get('confirmed_at')}

Your confirmation has been logged in our system. We will track the delivery status and update you accordingly.

If you need to make any changes, please reply to this email.

Best regards,
Quick Commerce AI System
            """
            
            return self.send_simple_email(subject, message)
            
        except Exception as e:
            logger.error(f"❌ Failed to send confirmation acknowledgment: {str(e)}")
            return False
    
    def test_email_connection(self):
        """
        Test the email connection and send a test email
        
        Returns:
            bool: True if test email sent successfully, False otherwise
        """
        try:
            test_subject = "🧪 Quick Commerce Email Service Test"
            test_message = f"""
            This is a test email from the Quick Commerce Email Service.
            
            ✅ Email service is working correctly!
            🕒 Test performed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            📧 From: {self.sender_email}
            📨 To: {self.receiver_email}
            
            If you receive this email, the email service is configured properly.
            """
            
            return self.send_simple_email(test_subject, test_message)
            
        except Exception as e:
            logger.error(f"❌ Email connection test failed: {str(e)}")
            return False

# Create a global instance for easy import
email_service = EmailService()

# Convenience functions for easy usage
def send_email(subject, message, to_email=None):
    """Send a simple email"""
    return email_service.send_simple_email(subject, message, to_email)

def send_report(report_data, report_type="General Report"):
    """Send a formatted report email"""
    return email_service.send_report_email(report_data, report_type)

def send_alert(alert_type, alert_message, severity="INFO"):
    """Send an alert email"""
    return email_service.send_alert_email(alert_type, alert_message, severity)

def process_reply(reply_content, alert_id=None):
    """Process confirmation reply from procurement team"""
    return email_service.process_confirmation_reply(reply_content, alert_id)

def send_acknowledgment(confirmation_data):
    """Send acknowledgment for received confirmation"""
    return email_service.send_confirmation_acknowledgment(confirmation_data)

def test_email():
    """Test email functionality"""
    return email_service.test_email_connection()

if __name__ == "__main__":
    # Test the email service
    print("🧪 Testing Email Service...")
    
    # Test basic email
    success = test_email()
    if success:
        print("✅ Email service is working!")
        
        # Test report email
        sample_report = {
            "total_products": 1500,
            "low_stock_items": 25,
            "total_sales_today": 50000,
            "top_selling_product": "Product A",
            "system_status": "All systems operational"
        }
        
        report_success = send_report(sample_report, "Daily Operations Report")
        if report_success:
            print("✅ Report email sent successfully!")
        
        # Test alert email
        alert_success = send_alert(
            "Low Stock Alert", 
            "Product XYZ has fallen below minimum stock levels. Immediate restocking required.",
            "WARNING"
        )
        if alert_success:
            print("✅ Alert email sent successfully!")
    else:
        print("❌ Email service test failed!")