# Email Service Integration Guide

## 📧 Quick Commerce Email Service Module

This module adds email functionality to the existing Quick Commerce AI chat application without modifying any original code.

## 🚀 Files Added:

1. **`email_service.py`** - Core email service module
2. **`email_integration.py`** - Integration helper for chat apps
3. **`email_demo.py`** - Demo and testing script
4. **`EMAIL_INTEGRATION_GUIDE.md`** - This guide

## ⚡ Quick Start:

### Test Email Service:
```bash
python email_demo.py
```

### Use in Chat App (No Code Changes Required):

```python
# Import the integration module
from email_integration import add_email_functionality_to_response

# In your existing chat route, wrap the response:
def chat_route():
    user_message = request.json.get('message')
    bot_response = your_existing_ai_function(user_message)
    
    # Add email functionality
    enhanced_response = add_email_functionality_to_response(user_message, bot_response)
    
    return jsonify({'response': enhanced_response})
```

## 📋 Email Features:

### 1. Simple Email Sending:
```python
from email_service import send_email
send_email("Subject", "Message content")
```

### 2. Formatted Reports:
```python
from email_service import send_report
report_data = {
    "total_products": 1500,
    "low_stock_items": 25,
    "revenue": 75000
}
send_report(report_data, "Daily Report")
```

### 3. Alert Emails:
```python
from email_service import send_alert
send_alert("Low Stock Alert", "Product XYZ is low", "WARNING")
```

### 4. Test Connection:
```python
from email_service import test_email
test_email()  # Sends test email
```

## 🎯 User Commands:

Users can now add these phrases to their chat queries:

- **"and send email"** - Emails the response
- **"email this report"** - Sends formatted report
- **"send test email"** - Tests email service
- **"alert me"** - Sends alert email

## 📧 Email Configuration:

The module is pre-configured with:
- **Sender**: berserkerswordman@gmail.com
- **Receiver**: berserkerswordman@gmail.com
- **App Password**: vlfd xesb gpup zmwv
- **SMTP**: Gmail (smtp.gmail.com:587)

## 🔧 Integration Examples:

### Example 1: Add to existing Flask route
```python
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    
    # Your existing AI processing
    ai_response = ai_agent.process_query(user_message)
    
    # Add email functionality (NEW - just this line!)
    from email_integration import add_email_functionality_to_response
    final_response = add_email_functionality_to_response(user_message, ai_response)
    
    return jsonify({'response': final_response})
```

### Example 2: Manual email sending
```python
# In any part of your code where you want to send emails
from email_service import send_report, send_alert

# Send daily report
daily_stats = get_daily_statistics()  # Your existing function
send_report(daily_stats, "Daily Operations Report")

# Send urgent alerts
if stock_level < minimum_threshold:
    send_alert("Low Stock Alert", f"Product {product_id} is low", "WARNING")
```

## 🧪 Testing:

1. **Run the demo:**
   ```bash
   python email_demo.py
   ```

2. **Test individual functions:**
   ```bash
   python email_service.py
   ```

3. **Test integration:**
   ```bash
   python email_integration.py
   ```

## 📨 Email Templates:

### Simple Email:
- Plain text format
- Basic subject and message

### Report Email:
- HTML formatted
- Professional styling
- Automatic data structuring
- Color-coded status indicators

### Alert Email:
- Severity-based formatting
- Urgent styling for critical alerts
- Structured alert information

## ⚠️ Notes:

1. **No Original Code Changes**: This module works alongside existing code
2. **Gmail App Password**: Uses app-specific password for security
3. **Error Handling**: Graceful failure with logging
4. **HTML Emails**: Beautiful formatting for reports
5. **Flexible Integration**: Can be added to any part of the application

## 🔍 Troubleshooting:

### Email not sending:
1. Check internet connection
2. Verify Gmail app password
3. Check spam folder
4. Run `python email_service.py` for detailed error logs

### Integration issues:
1. Ensure `email_integration.py` is in the same directory
2. Check import statements
3. Verify user message contains email keywords

## 🚀 Advanced Usage:

### Custom email templates:
```python
from email_service import EmailService
email_service = EmailService()
email_service.send_html_email("Subject", "<h1>Custom HTML</h1>")
```

### Scheduled reports:
```python
import schedule
import time

def send_daily_report():
    report_data = get_system_stats()
    send_report(report_data, "Daily System Report")

schedule.every().day.at("09:00").do(send_daily_report)

while True:
    schedule.run_pending()
    time.sleep(60)
```

---

✅ **Ready to use!** The email service is completely standalone and can be integrated without touching any existing code.