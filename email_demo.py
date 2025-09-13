"""
Email Functionality Demo for Quick Commerce AI
Demonstrates how to use the email service without modifying existing code
"""

from email_service import send_email, send_report, send_alert, test_email
from email_integration import add_email_functionality_to_response, EmailIntegration
import time

def demo_email_functionality():
    """Demonstrate all email features"""
    
    print("🚀 Quick Commerce Email Service Demo")
    print("=" * 50)
    
    # Test 1: Basic email connection
    print("\n1️⃣ Testing Email Connection...")
    success = test_email()
    if success:
        print("✅ Email service is working!")
    else:
        print("❌ Email connection failed!")
        return
    
    time.sleep(2)
    
    # Test 2: Send a simple email
    print("\n2️⃣ Sending Simple Email...")
    simple_success = send_email(
        "Quick Commerce Demo", 
        "This is a demo email from the Quick Commerce system!"
    )
    if simple_success:
        print("✅ Simple email sent!")
    
    time.sleep(2)
    
    # Test 3: Send a formatted report
    print("\n3️⃣ Sending Formatted Report...")
    sample_report_data = {
        "total_products": 1500,
        "low_stock_items": 25,
        "out_of_stock_items": 5,
        "total_sales_today": 75000,
        "top_selling_product": "Product #561099",
        "system_status": "All systems operational",
        "active_users": 245,
        "pending_orders": 156
    }
    
    report_success = send_report(sample_report_data, "Daily Operations Report")
    if report_success:
        print("✅ Report email sent!")
    
    time.sleep(2)
    
    # Test 4: Send an alert
    print("\n4️⃣ Sending Alert Email...")
    alert_success = send_alert(
        "Low Stock Alert",
        "Multiple products have fallen below minimum stock levels. Immediate restocking required for: Product A, Product B, Product C.",
        "WARNING"
    )
    if alert_success:
        print("✅ Alert email sent!")
    
    time.sleep(2)
    
    # Test 5: Integration with chat responses
    print("\n5️⃣ Testing Chat Integration...")
    
    sample_user_queries = [
        "Show me inventory report and send email",
        "Give me sales data and email it to me",
        "Send test email",
        "Alert me about critical stock levels"
    ]
    
    sample_bot_response = """
    📊 INVENTORY ANALYSIS
    
    Total Products: 1,500
    Low Stock Items: 25
    Out of Stock: 5
    Total Sales Today: $75,000
    
    Top Products:
    - Product #561099: 2,185 units
    - Product #442301: 1,876 units
    - Product #398475: 1,543 units
    
    System Status: All operational
    """
    
    integration = EmailIntegration()
    
    for query in sample_user_queries:
        print(f"\n🗣️ User: {query}")
        enhanced_response = add_email_functionality_to_response(query, sample_bot_response)
        print(f"🤖 Bot: {enhanced_response[-100:]}...")  # Show last 100 chars
        time.sleep(1)
    
    print("\n🎉 Demo completed! Check your email inbox for all the test emails.")
    print("\n📋 Integration Instructions:")
    print("To add email functionality to your existing chat app:")
    print("1. Import the email_integration module")
    print("2. Wrap your bot responses with add_email_functionality_to_response()")
    print("3. Users can now add 'send email' to their queries!")

def quick_email_test():
    """Quick test function for immediate email sending"""
    
    print("📧 Quick Email Test")
    print("-" * 20)
    
    # Ask user what they want to send
    print("\nChoose test type:")
    print("1. Test connection")
    print("2. Simple email")
    print("3. Report email")
    print("4. Alert email")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        success = test_email()
        print("✅ Test email sent!" if success else "❌ Test failed!")
    
    elif choice == "2":
        subject = input("Enter subject: ").strip() or "Quick Commerce Test"
        message = input("Enter message: ").strip() or "This is a test message."
        success = send_email(subject, message)
        print("✅ Email sent!" if success else "❌ Email failed!")
    
    elif choice == "3":
        report_data = {
            "timestamp": "2025-09-13 21:30:00",
            "total_products": 1500,
            "active_orders": 156,
            "revenue_today": 75000,
            "system_status": "Operational"
        }
        success = send_report(report_data, "Test Report")
        print("✅ Report sent!" if success else "❌ Report failed!")
    
    elif choice == "4":
        alert_type = input("Enter alert type: ").strip() or "Test Alert"
        alert_msg = input("Enter alert message: ").strip() or "This is a test alert."
        severity = input("Enter severity (INFO/WARNING/CRITICAL): ").strip().upper() or "INFO"
        success = send_alert(alert_type, alert_msg, severity)
        print("✅ Alert sent!" if success else "❌ Alert failed!")
    
    else:
        print("❌ Invalid choice!")

if __name__ == "__main__":
    print("🏢 Quick Commerce Email Service")
    print("Choose demo mode:")
    print("1. Full demo (sends multiple test emails)")
    print("2. Quick test (single email)")
    
    mode = input("\nEnter choice (1-2): ").strip()
    
    if mode == "1":
        demo_email_functionality()
    elif mode == "2":
        quick_email_test()
    else:
        print("Running quick test by default...")
        quick_email_test()