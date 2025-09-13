"""
Email Integration Example for Chat Application
Demonstrates how to use the email service module with the existing chat app
"""

from email_service import send_email, send_report, send_alert, test_email
import json
from datetime import datetime

class EmailIntegration:
    """Integration class to add email functionality to the chat app"""
    
    def __init__(self):
        self.email_keywords = [
            'send email', 'email report', 'send report', 'notify', 'alert',
            'email this', 'send notification', 'email summary'
        ]
    
    def check_email_request(self, user_message):
        """
        Check if user message contains email-related keywords
        
        Args:
            user_message (str): User's input message
            
        Returns:
            bool: True if email functionality is requested
        """
        message_lower = user_message.lower()
        return any(keyword in message_lower for keyword in self.email_keywords)
    
    def process_email_request(self, user_message, chat_response):
        """
        Process email request and send appropriate email
        
        Args:
            user_message (str): User's input message
            chat_response (str): Chat bot's response
            
        Returns:
            str: Confirmation message about email status
        """
        try:
            message_lower = user_message.lower()
            
            # Test email functionality
            if 'test email' in message_lower:
                success = test_email()
                if success:
                    return "✅ Test email sent successfully! Check your inbox."
                else:
                    return "❌ Failed to send test email. Please check email configuration."
            
            # Send report email
            elif any(keyword in message_lower for keyword in ['report', 'summary', 'analysis']):
                # Extract data from chat response for the report
                report_data = self.extract_report_data(chat_response)
                
                # Determine report type based on user message
                if 'inventory' in message_lower:
                    report_type = "Inventory Report"
                elif 'sales' in message_lower:
                    report_type = "Sales Report"
                elif 'product' in message_lower:
                    report_type = "Product Analysis Report"
                else:
                    report_type = "General Report"
                
                success = send_report(report_data, report_type)
                if success:
                    return f"📧 {report_type} has been emailed successfully!"
                else:
                    return "❌ Failed to send report email."
            
            # Send alert email
            elif any(keyword in message_lower for keyword in ['alert', 'urgent', 'critical']):
                alert_type = "System Alert"
                severity = "WARNING"
                
                if 'critical' in message_lower or 'urgent' in message_lower:
                    severity = "CRITICAL"
                elif 'info' in message_lower:
                    severity = "INFO"
                
                success = send_alert(alert_type, chat_response, severity)
                if success:
                    return f"🚨 {severity} alert has been emailed successfully!"
                else:
                    return "❌ Failed to send alert email."
            
            # General email sending
            else:
                subject = f"Quick Commerce Update - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
                message_body = f"""
Quick Commerce System Update

User Query: {user_message}

System Response:
{chat_response}

Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                """
                
                success = send_email(subject, message_body)
                if success:
                    return "📧 Email sent successfully with the conversation details!"
                else:
                    return "❌ Failed to send email."
        
        except Exception as e:
            return f"❌ Email processing error: {str(e)}"
    
    def extract_report_data(self, chat_response):
        """
        Extract structured data from chat response for email reports
        
        Args:
            chat_response (str): Chat bot's response
            
        Returns:
            dict: Structured data for email report
        """
        try:
            report_data = {
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "response_content": chat_response
            }
            
            # Extract numerical data if present
            import re
            
            # Look for numbers in the response
            numbers = re.findall(r'\d+(?:,\d{3})*(?:\.\d{2})?', chat_response)
            if numbers:
                report_data["key_metrics"] = numbers[:5]  # First 5 numbers found
            
            # Look for product IDs
            product_ids = re.findall(r'\b\d{6}\b', chat_response)
            if product_ids:
                report_data["product_ids"] = product_ids
            
            # Look for status indicators
            if "low stock" in chat_response.lower():
                report_data["stock_status"] = "Low stock detected"
            elif "out of stock" in chat_response.lower():
                report_data["stock_status"] = "Out of stock items found"
            elif "good stock" in chat_response.lower():
                report_data["stock_status"] = "Stock levels are good"
            
            # Look for sales data
            if "sales" in chat_response.lower():
                report_data["report_type"] = "Sales Analysis"
            elif "inventory" in chat_response.lower():
                report_data["report_type"] = "Inventory Analysis"
            elif "demand" in chat_response.lower():
                report_data["report_type"] = "Demand Forecast"
            else:
                report_data["report_type"] = "General Analysis"
            
            return report_data
            
        except Exception as e:
            return {
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "response_content": chat_response,
                "error": f"Data extraction error: {str(e)}"
            }

# Example usage function that can be added to the existing chat app
def add_email_functionality_to_response(user_message, bot_response):
    """
    Function to add email functionality to existing chat responses
    
    Args:
        user_message (str): User's input
        bot_response (str): Bot's response
        
    Returns:
        str: Enhanced response with email functionality
    """
    email_integration = EmailIntegration()
    
    # Check if user wants email functionality
    if email_integration.check_email_request(user_message):
        email_result = email_integration.process_email_request(user_message, bot_response)
        return f"{bot_response}\n\n{email_result}"
    
    # Add email suggestion for important data
    elif any(keyword in user_message.lower() for keyword in ['report', 'analysis', 'summary']):
        email_suggestion = "\n\n💡 Tip: Add 'send email' to your query to receive this report via email!"
        return f"{bot_response}{email_suggestion}"
    
    return bot_response

# Test the integration
if __name__ == "__main__":
    print("🧪 Testing Email Integration...")
    
    # Test email check
    integration = EmailIntegration()
    
    test_messages = [
        "Show me inventory and send email",
        "Give me sales report and email it",
        "Send test email",
        "Alert me about low stock items",
        "Regular inventory query"
    ]
    
    for message in test_messages:
        is_email_request = integration.check_email_request(message)
        print(f"Message: '{message}' - Email request: {is_email_request}")
    
    print("\n✅ Email Integration module ready!")
    print("📋 Usage Instructions:")
    print("1. Import: from email_integration import add_email_functionality_to_response")
    print("2. Use: enhanced_response = add_email_functionality_to_response(user_input, bot_response)")
    print("3. Return the enhanced_response instead of bot_response")