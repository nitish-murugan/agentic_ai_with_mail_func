#!/usr/bin/env python3
"""
Demo script to showcase the dynamic analytics functionality
"""

import requests
import json
import time
from datetime import datetime

def test_analytics_api(base_url="http://localhost:5000"):
    """Test the analytics API with different parameters"""
    
    print("=" * 60)
    print("QUICK COMMERCE ANALYTICS - DYNAMIC REFRESH DEMO")
    print("=" * 60)
    print(f"Testing analytics API at: {base_url}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Test different analysis periods
    analysis_periods = [7, 30, 60, 90]
    
    print("📊 UNDERPERFORMING CITIES ANALYSIS")
    print("-" * 40)
    
    for days in analysis_periods:
        try:
            response = requests.get(f"{base_url}/api/underperforming?days={days}")
            if response.status_code == 200:
                data = response.json()
                cities_count = len(data.get('underperforming_cities', []))
                total_analyzed = data.get('total_cities_analyzed', 0)
                avg_sales = data.get('average_units_sold', 0)
                
                print(f"📅 {days:2d} days: {cities_count:2d} underperforming / {total_analyzed:2d} total cities")
                print(f"   Average sales: {avg_sales:.1f} units")
                
                # Show top 3 underperforming cities
                if data.get('underperforming_cities'):
                    print("   Top underperforming:")
                    for i, city in enumerate(data['underperforming_cities'][:3], 1):
                        print(f"   {i}. {city['city_name']}: {city['performance_vs_avg']:.1f}% of avg")
                print()
            else:
                print(f"❌ Error for {days} days: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error for {days} days: {str(e)}")
    
    # Test restock alerts with fixed threshold
    print("🚨 RESTOCK ALERTS ANALYSIS")
    print("-" * 40)
    
    try:
        response = requests.get(f"{base_url}/api/restock_alerts?limit=20")
        if response.status_code == 200:
            data = response.json()
            total_alerts = data.get('total_alerts', 0)
            critical_count = data.get('critical_count', 0)
            
            print(f"⏰ Fixed 7 days threshold: {total_alerts:2d} total alerts, {critical_count:2d} critical")
            
            # Show critical alerts
            if data.get('restock_alerts'):
                critical_alerts = [alert for alert in data['restock_alerts'] 
                                 if alert.get('severity') == 'CRITICAL']
                if critical_alerts:
                    print("   Critical items:")
                    for alert in critical_alerts[:3]:
                        print(f"   - Product {alert['product_id']} in {alert['city_name']}: "
                            f"{alert['days_remaining']:.1f} days left")
            print()
        else:
            print(f"❌ Error fetching restock alerts: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error fetching restock alerts: {str(e)}")
    
    print("✅ Analytics API testing completed!")
    print()
    print("💡 HOW TO USE THE DYNAMIC ANALYTICS:")
    print("1. Open the analytics page: http://localhost:5000/analytics")
    print("2. Change the 'Analysis Period (Days)' dropdown")
    print("3. Click 'Refresh Analytics' to see updated data")
    print("4. The page will automatically refresh every 10 minutes")
    print("5. Restock alerts use a fixed 7-day threshold")
    print()
    print("🔄 The data will update dynamically without affecting other components!")

if __name__ == "__main__":
    import sys
    
    # Check if server URL is provided
    server_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:5000"
    
    try:
        test_analytics_api(server_url)
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")
        print("\n💡 Make sure the Flask server is running:")
        print("   python3 app.py") 