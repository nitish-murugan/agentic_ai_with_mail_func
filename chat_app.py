"""
Agentic AI Chat Application for Quick Commerce Operations
Hardcoded CSV Data Implementation with Beautiful UI
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.utils import PlotlyJSONEncoder
import json
from datetime import datetime, timedelta
import os
import re

app = Flask(__name__, template_folder='chat_templates', static_folder='chat_static')
CORS(app)

class HardcodedQuickCommerceAI:
    def __init__(self):
        self.load_csv_data()
        self.process_data()
        
    def load_csv_data(self):
        """Load and hardcode data from CSV files"""
        try:
            # Load sales data
            sales_path = os.path.join('dataset', 'salesData.csv')
            inventory_path = os.path.join('dataset', 'inventoryData.csv')
            
            if os.path.exists(sales_path):
                self.sales_data = pd.read_csv(sales_path)
                print(f"✅ Loaded {len(self.sales_data)} sales records")
            else:
                print("❌ Sales data not found, using sample data")
                self.create_sample_sales_data()
                
            if os.path.exists(inventory_path):
                self.inventory_data = pd.read_csv(inventory_path)
                print(f"✅ Loaded {len(self.inventory_data)} inventory records")
            else:
                print("❌ Inventory data not found, using sample data")
                self.create_sample_inventory_data()
                
        except Exception as e:
            print(f"Error loading CSV files: {e}")
            self.create_sample_sales_data()
            self.create_sample_inventory_data()
    
    def create_sample_sales_data(self):
        """Create sample sales data if CSV not available"""
        cities = ['mumbai', 'delhi', 'bangalore', 'hyderabad', 'chennai', 'pune', 'kolkata', 'ahmedabad']
        products = ['Baby Formula', 'Organic Food', 'Diapers', 'Baby Lotion', 'Fruit Puree', 'Baby Wipes']
        
        data = []
        for i in range(1000):
            data.append({
                'date': (datetime.now() - timedelta(days=np.random.randint(0, 30))).strftime('%Y-%m-%d'),
                'city_name': np.random.choice(cities),
                'product_name': np.random.choice(products),
                'product_id': np.random.randint(100, 999),
                'units_sold': np.random.randint(10, 200),
                'gross_merchandise_value': np.random.randint(1000, 10000),
                'category': 'Baby Care'
            })
        self.sales_data = pd.DataFrame(data)
    
    def create_sample_inventory_data(self):
        """Create sample inventory data if CSV not available"""
        cities = ['mumbai', 'delhi', 'bangalore', 'hyderabad', 'chennai', 'pune', 'kolkata', 'ahmedabad']
        products = ['Baby Formula', 'Organic Food', 'Diapers', 'Baby Lotion', 'Fruit Puree', 'Baby Wipes']
        
        data = []
        for city in cities:
            for product in products:
                data.append({
                    'city_name': city,
                    'product_name': product,
                    'product_id': np.random.randint(100, 999),
                    'stock_quantity': np.random.randint(50, 500),
                    'warehouse_id': f"WH_{city.upper()}_001"
                })
        self.inventory_data = pd.DataFrame(data)
    
    def process_data(self):
        """Process and clean the hardcoded data"""
        # Standardize city names
        if 'city_name' in self.sales_data.columns:
            self.sales_data['city_name'] = self.sales_data['city_name'].str.lower().str.strip()
        if 'city_name' in self.inventory_data.columns:
            self.inventory_data['city_name'] = self.inventory_data['city_name'].str.lower().str.strip()
        
        # Convert date if exists
        if 'date' in self.sales_data.columns:
            self.sales_data['date'] = pd.to_datetime(self.sales_data['date'])
        
        # Ensure numeric columns
        numeric_sales_cols = ['units_sold', 'gross_merchandise_value', 'product_id']
        for col in numeric_sales_cols:
            if col in self.sales_data.columns:
                self.sales_data[col] = pd.to_numeric(self.sales_data[col], errors='coerce').fillna(0)
        
        if 'stock_quantity' in self.inventory_data.columns:
            self.inventory_data['stock_quantity'] = pd.to_numeric(self.inventory_data['stock_quantity'], errors='coerce').fillna(0)
    
    def analyze_query(self, user_query):
        """Analyze user query and route to appropriate handler"""
        query_lower = user_query.lower()
        
        # Extract numbers from query
        numbers = re.findall(r'\b\d+\b', user_query)
        
        # More specific keyword matching
        if 'allocate' in query_lower:
            return self.handle_allocation_query(user_query, numbers)
        elif 'predict' in query_lower:
            return self.handle_demand_prediction()
        elif 'restock' in query_lower:
            return self.handle_restocking_analysis()
        elif any(word in query_lower for word in ['underperform', 'worst', 'poor', 'low sales']):
            return self.handle_underperforming_cities()
        elif any(word in query_lower for word in ['city', 'cities', 'performance']):
            return self.handle_city_analysis()
        else:
            return self.handle_general_query()
    
    def handle_allocation_query(self, query, numbers):
        """Handle inventory allocation with hardcoded data"""
        # Extract units to allocate
        units_to_allocate = 1000  # default
        if numbers:
            units_to_allocate = int(numbers[0])
        
        # Get sales performance by city (last 7 days)
        recent_date = self.sales_data['date'].max() if 'date' in self.sales_data.columns else datetime.now()
        cutoff_date = recent_date - timedelta(days=7) if isinstance(recent_date, datetime) else datetime.now() - timedelta(days=7)
        
        if 'date' in self.sales_data.columns:
            recent_sales = self.sales_data[self.sales_data['date'] >= cutoff_date]
        else:
            recent_sales = self.sales_data.sample(frac=0.7)  # Sample 70% as "recent"
        
        # Calculate city-wise demand
        city_performance = recent_sales.groupby('city_name').agg({
            'units_sold': 'sum',
            'gross_merchandise_value': 'sum'
        }).reset_index()
        
        total_sales = city_performance['units_sold'].sum()
        city_performance['percentage'] = (city_performance['units_sold'] / total_sales * 100).round(1)
        city_performance['allocated_units'] = (city_performance['percentage'] / 100 * units_to_allocate).astype(int)
        city_performance = city_performance.sort_values('allocated_units', ascending=False)
        
        # Create visualization
        fig = px.pie(
            city_performance.head(8),
            values='allocated_units',
            names='city_name',
            title=f'Smart Allocation of {units_to_allocate} Units Based on Sales Performance',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        
        fig.update_traces(textposition='inside', textinfo='percent+label+value')
        fig.update_layout(
            font=dict(size=14),
            showlegend=True,
            height=500,
            margin=dict(t=50, b=50, l=50, r=50)
        )
        
        allocation_chart = json.dumps(fig, cls=PlotlyJSONEncoder)
        
        # Generate response
        response = f"🎯 **Smart Inventory Allocation for {units_to_allocate} Units**\n\n"
        response += f"📊 **Analysis**: Based on recent sales performance, here's the optimal distribution:\n"
        response += f"🔥 **High-demand cities get priority allocation for maximum ROI**\n\n"
        
        # Create table data
        table_data = []
        for _, row in city_performance.head(8).iterrows():
            table_data.append({
                'City': row['city_name'].title(),
                'Allocated Units': f"{row['allocated_units']:,}",
                'Market Share': f"{row['percentage']:.1f}%",
                'Recent Sales': f"{int(row['units_sold']):,}",
                'Revenue': f"₹{int(row['gross_merchandise_value']):,}"
            })
        
        return {
            'response': response,
            'visualizations': {'allocation_chart': allocation_chart},
            'data_table': table_data,
            'actionable_insights': [
                f"🏆 Top priority: {city_performance.iloc[0]['city_name'].title()} ({city_performance.iloc[0]['allocated_units']} units)",
                f"📈 Total cities served: {len(city_performance)}",
                f"⚡ Allocation optimized for demand patterns"
            ]
        }
    
    def handle_demand_prediction(self):
        """Handle demand prediction analysis"""
        # Calculate demand trends by city
        city_demand = self.sales_data.groupby('city_name').agg({
            'units_sold': ['sum', 'mean', 'count'],
            'gross_merchandise_value': 'sum'
        }).round(2)
        
        city_demand.columns = ['total_sales', 'avg_daily_sales', 'transactions', 'total_revenue']
        city_demand = city_demand.reset_index()
        
        # Predict next week demand (simple trend analysis)
        city_demand['predicted_demand'] = (city_demand['avg_daily_sales'] * 7 * 1.1).astype(int)  # 10% growth assumption
        city_demand['demand_category'] = pd.cut(
            city_demand['predicted_demand'], 
            bins=3, 
            labels=['Low', 'Medium', 'High']
        )
        
        city_demand = city_demand.sort_values('predicted_demand', ascending=False)
        
        # Create visualization
        fig = go.Figure()
        
        colors = {'High': 'red', 'Medium': 'orange', 'Low': 'green'}
        
        for category in ['High', 'Medium', 'Low']:
            category_data = city_demand[city_demand['demand_category'] == category]
            fig.add_trace(go.Bar(
                name=f'{category} Demand',
                x=category_data['city_name'],
                y=category_data['predicted_demand'],
                marker_color=colors[category],
                text=category_data['predicted_demand'],
                textposition='auto'
            ))
        
        fig.update_layout(
            title='📈 7-Day Demand Forecast by City',
            xaxis_title='Cities',
            yaxis_title='Predicted Units Demand',
            height=500,
            barmode='group',
            showlegend=True
        )
        
        demand_chart = json.dumps(fig, cls=PlotlyJSONEncoder)
        
        # Generate response
        response = "🔮 **Demand Prediction Analysis - Next 7 Days**\n\n"
        response += "📊 **AI-powered demand forecasting shows expected city-wise requirements**\n"
        response += "🎯 **High-demand cities need immediate attention for inventory planning**\n\n"
        
        # Create table data
        table_data = []
        for _, row in city_demand.iterrows():
            table_data.append({
                'City': row['city_name'].title(),
                'Predicted Demand': f"{row['predicted_demand']:,} units",
                'Category': row['demand_category'],
                'Current Avg': f"{row['avg_daily_sales']:.0f}/day",
                'Total Revenue': f"₹{int(row['total_revenue']):,}"
            })
        
        return {
            'response': response,
            'visualizations': {'demand_chart': demand_chart},
            'data_table': table_data,
            'actionable_insights': [
                f"🔥 Highest demand: {city_demand.iloc[0]['city_name'].title()} ({city_demand.iloc[0]['predicted_demand']} units)",
                f"📊 Total predicted demand: {city_demand['predicted_demand'].sum():,} units",
                f"⚡ {len(city_demand[city_demand['demand_category'] == 'High'])} cities in high-demand category"
            ]
        }
    
    def handle_restocking_analysis(self):
        """Handle restocking analysis with email prompt - show more detailed results"""
        # Calculate stock levels vs sales velocity for all cities
        city_sales = self.sales_data.groupby('city_name')['units_sold'].mean().reset_index()
        city_sales.columns = ['city_name', 'avg_daily_sales']
        
        # Merge with inventory - get all cities from CSV
        stock_analysis = self.inventory_data.groupby('city_name')['stock_quantity'].sum().reset_index()
        stock_analysis = stock_analysis.merge(city_sales, on='city_name', how='left')
        stock_analysis['avg_daily_sales'] = stock_analysis['avg_daily_sales'].fillna(0)
        
        # Calculate days of stock remaining
        stock_analysis['days_remaining'] = (stock_analysis['stock_quantity'] / 
                                          (stock_analysis['avg_daily_sales'] + 1)).round(1)
        
        # Add restock priority and recommended order quantity
        stock_analysis['restock_priority'] = stock_analysis['days_remaining'].apply(
            lambda x: 'URGENT' if x < 2 else 'HIGH' if x < 5 else 'MEDIUM' if x < 10 else 'LOW'
        )
        stock_analysis['recommended_order'] = (stock_analysis['avg_daily_sales'] * 14).astype(int)  # 14 days worth
        
        # Sort by urgency and days remaining
        stock_analysis = stock_analysis.sort_values(['days_remaining', 'avg_daily_sales'], ascending=[True, False])
        
        # Show at least 10+ rows as requested
        display_cities = stock_analysis.head(max(15, len(stock_analysis)))  # Show at least 15 or all cities
        critical_cities = stock_analysis[stock_analysis['days_remaining'] < 5]
        urgent_cities = stock_analysis[stock_analysis['days_remaining'] < 2]
        
        # Create visualization
        fig = go.Figure()
        
        # Color coding based on urgency
        color_map = {'URGENT': 'red', 'HIGH': 'orange', 'MEDIUM': 'yellow', 'LOW': 'green'}
        colors = [color_map[priority] for priority in display_cities['restock_priority']]
        
        fig.add_trace(go.Scatter(
            x=display_cities['avg_daily_sales'],
            y=display_cities['stock_quantity'],
            mode='markers+text',
            text=display_cities['city_name'],
            textposition='top center',
            marker=dict(
                size=display_cities['days_remaining'] * 3,
                color=colors,
                line=dict(width=2, color='black'),
                showscale=False
            ),
            name='Cities',
            hovertemplate='<b>%{text}</b><br>' +
                         'Daily Sales: %{x}<br>' +
                         'Stock: %{y}<br>' +
                         'Days Remaining: %{customdata}<br>' +
                         '<extra></extra>',
            customdata=display_cities['days_remaining']
        ))
        
        fig.update_layout(
            title='🚨 Complete Stock Analysis - All Cities Restocking Priority',
            xaxis_title='Average Daily Sales (Units)',
            yaxis_title='Current Stock Quantity (Units)',
            height=600,
            showlegend=False
        )
        
        # Add reference lines
        fig.add_hline(y=display_cities['stock_quantity'].mean(), 
                     line_dash="dash", annotation_text="Average Stock Level")
        fig.add_vline(x=display_cities['avg_daily_sales'].mean(), 
                     line_dash="dash", annotation_text="Average Daily Sales")
        
        restock_chart = json.dumps(fig, cls=PlotlyJSONEncoder)
        
        # Generate response
        response = "🚨 **Complete Restocking Analysis - All Cities**\n\n"
        response += f"📊 **Comprehensive analysis of {len(display_cities)} cities from CSV data**\n"
        response += f"⚡ **{len(critical_cities)} cities need restocking within 5 days**\n"
        response += f"🔴 **{len(urgent_cities)} cities are in URGENT status (< 2 days)**\n\n"
        
        # Create comprehensive table data
        table_data = []
        for _, row in display_cities.iterrows():
            priority_icon = {
                'URGENT': '🔴',
                'HIGH': '🟡', 
                'MEDIUM': '🟢',
                'LOW': '🔵'
            }
            
            table_data.append({
                'City': row['city_name'].title(),
                'Days Left': f"{row['days_remaining']:.1f} days",
                'Current Stock': f"{int(row['stock_quantity']):,} units",
                'Daily Sales': f"{row['avg_daily_sales']:.0f} units/day",
                'Priority': f"{priority_icon[row['restock_priority']]} {row['restock_priority']}",
                'Recommended Order': f"{row['recommended_order']:,} units"
            })
        
        # Email prompt for urgent cities
        email_needed = len(urgent_cities) > 0
        email_cities = urgent_cities['city_name'].str.title().tolist() if email_needed else []
        
        return {
            'response': response,
            'visualizations': {'restock_chart': restock_chart},
            'data_table': table_data,
            'email_prompt': email_needed,
            'email_cities': email_cities,
            'actionable_insights': [
                f"🚨 {len(urgent_cities)} cities need immediate restocking (< 2 days stock)",
                f"📧 Email alerts recommended for {len(email_cities)} critical locations",
                f"📦 Total recommended restock: {display_cities['recommended_order'].sum():,} units",
                f"💰 Priority cities investment: ₹{(critical_cities['recommended_order'].sum() * 100):,}"
            ]
        }
    
    def handle_underperforming_cities(self):
        """Handle underperforming cities analysis"""
        # Calculate performance metrics
        city_performance = self.sales_data.groupby('city_name').agg({
            'units_sold': ['sum', 'mean'],
            'gross_merchandise_value': 'sum'
        }).round(2)
        
        city_performance.columns = ['total_sales', 'avg_sales', 'total_revenue']
        city_performance = city_performance.reset_index()
        
        # Identify underperforming cities (bottom 30%)
        threshold = city_performance['total_sales'].quantile(0.3)
        underperforming = city_performance[city_performance['total_sales'] <= threshold]
        underperforming = underperforming.sort_values('total_sales')
        
        # Create visualization
        fig = px.bar(
            city_performance.sort_values('total_sales'),
            x='city_name',
            y='total_sales',
            title='📉 City Performance Analysis - Sales Comparison',
            color='total_sales',
            color_continuous_scale='RdYlGn'
        )
        
        fig.update_layout(height=500, xaxis_title='Cities', yaxis_title='Total Sales')
        performance_chart = json.dumps(fig, cls=PlotlyJSONEncoder)
        
        response = "📉 **Underperforming Cities Analysis**\n\n"
        response += f"🎯 **{len(underperforming)} cities need attention and strategy review**\n"
        response += f"💡 **Focus on marketing and promotional activities in these areas**\n\n"
        
        # Create table data
        table_data = []
        for _, row in underperforming.iterrows():
            table_data.append({
                'City': row['city_name'].title(),
                'Total Sales': f"{int(row['total_sales']):,} units",
                'Avg Daily': f"{row['avg_sales']:.0f} units",
                'Revenue': f"₹{int(row['total_revenue']):,}",
                'Status': "⚠️ Needs Attention"
            })
        
        return {
            'response': response,
            'visualizations': {'performance_chart': performance_chart},
            'data_table': table_data,
            'actionable_insights': [
                f"📊 Worst performer: {underperforming.iloc[0]['city_name'].title()}",
                f"💰 Revenue gap: ₹{int(city_performance['total_revenue'].max() - underperforming['total_revenue'].min()):,}",
                f"🎯 Potential for improvement with targeted campaigns"
            ]
        }
    
    def handle_city_analysis(self):
        """Handle general city analysis"""
        city_stats = self.sales_data.groupby('city_name').agg({
            'units_sold': ['sum', 'mean', 'count'],
            'gross_merchandise_value': 'sum'
        }).round(2)
        
        city_stats.columns = ['total_sales', 'avg_sales', 'transactions', 'revenue']
        city_stats = city_stats.reset_index().sort_values('total_sales', ascending=False)
        
        # Create visualization
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name='Sales Volume',
            x=city_stats['city_name'],
            y=city_stats['total_sales'],
            yaxis='y1',
            marker_color='lightblue'
        ))
        
        fig.add_trace(go.Scatter(
            name='Revenue',
            x=city_stats['city_name'],
            y=city_stats['revenue'],
            yaxis='y2',
            mode='lines+markers',
            marker_color='red'
        ))
        
        fig.update_layout(
            title='🏙️ Comprehensive City Performance Dashboard',
            xaxis_title='Cities',
            yaxis=dict(title='Sales Volume', side='left'),
            yaxis2=dict(title='Revenue (₹)', side='right', overlaying='y'),
            height=500
        )
        
        city_chart = json.dumps(fig, cls=PlotlyJSONEncoder)
        
        response = "🏙️ **City Performance Overview**\n\n"
        response += f"📊 **Complete analysis of all {len(city_stats)} active cities**\n"
        response += f"🏆 **Performance ranking based on sales volume and revenue**\n\n"
        
        # Create table data
        table_data = []
        for i, row in city_stats.iterrows():
            rank = i + 1
            table_data.append({
                'Rank': f"#{rank}",
                'City': row['city_name'].title(),
                'Total Sales': f"{int(row['total_sales']):,} units",
                'Revenue': f"₹{int(row['revenue']):,}",
                'Transactions': f"{int(row['transactions']):,}"
            })
        
        return {
            'response': response,
            'visualizations': {'city_chart': city_chart},
            'data_table': table_data,
            'actionable_insights': [
                f"🥇 Top performer: {city_stats.iloc[0]['city_name'].title()}",
                f"💰 Total revenue: ₹{int(city_stats['revenue'].sum()):,}",
                f"📈 Average per city: {int(city_stats['total_sales'].mean()):,} units"
            ]
        }
    
    def handle_general_query(self):
        """Handle general queries with overview"""
        total_cities = len(self.sales_data['city_name'].unique())
        total_sales = self.sales_data['units_sold'].sum()
        total_revenue = self.sales_data['gross_merchandise_value'].sum()
        
        response = "🤖 **Quick Commerce AI Assistant**\n\n"
        response += f"📊 **System Overview**: Managing {total_cities} cities with {total_sales:,} units sold\n"
        response += f"💰 **Total Revenue**: ₹{int(total_revenue):,}\n\n"
        response += f"💡 **Available Commands**:\n"
        response += f"• 'Allocate 1000 units' - Smart inventory allocation\n"
        response += f"• 'Predict demand' - City-wise demand forecasting\n"
        response += f"• 'Restocking analysis' - Stock level monitoring\n"
        response += f"• 'Underperforming cities' - Performance analysis\n"
        
        return {
            'response': response,
            'visualizations': {},
            'data_table': None,
            'actionable_insights': [
                "System ready for operational queries",
                "All CSV data loaded and processed",
                "Real-time analysis available"
            ]
        }

# Initialize AI system
ai_system = HardcodedQuickCommerceAI()

@app.route('/')
def index():
    """Main chat interface"""
    return render_template('chat_interface.html')

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    """Process chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({"error": "No message provided"})
        
        # Process with AI system
        result = ai_system.analyze_query(user_message)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            "response": f"❌ Error processing request: {str(e)}",
            "visualizations": {},
            "data_table": None,
            "actionable_insights": ["Please try again with a different query"]
        })

@app.route('/api/send_email', methods=['POST'])
def send_email():
    """Handle email sending for restocking alerts"""
    try:
        # Import email service module
        from email_service import send_alert
        
        data = request.get_json()
        cities = data.get('cities', [])
        
        if not cities:
            return jsonify({
                "success": False,
                "message": "No cities provided for email alert"
            })
        
        # Send individual emails for each city
        sent_emails = []
        failed_emails = []
        
        for city in cities:
            city_name = city.title()
            subject = f"URGENT: Restocking Required - {city_name}"
            
            alert_message = f"""
URGENT RESTOCKING ALERT - {city_name}

Dear Procurement Team,

Critical inventory levels detected for {city_name} warehouse.

Stock level: Less than 2 days remaining - IMMEDIATE ACTION REQUIRED

REQUIRED ACTIONS:

1. Generate PO for {city_name} warehouse

2. Contact suppliers for 24-48 hour expedited delivery

3. Coordinate with warehouse team for receiving

4. Update inventory tracking systems

CHECKLIST:

□ Generate and submit PO

□ Confirm supplier availability

□ Notify warehouse team

□ Track delivery status

Alert ID: QC-{datetime.now().strftime('%Y%m%d%H%M%S')}-{city_name.upper()}

Generated: {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}

Please confirm completion by replying to this email.

Best regards,
Quick Commerce AI System
            """
            
            # Send the email using the email service
            email_success = send_alert(
                alert_type=f"Restocking Required - {city_name}",
                alert_message=alert_message,
                severity="CRITICAL"
            )
            
            if email_success:
                sent_emails.append(city_name)
            else:
                failed_emails.append(city_name)
        
        # Prepare response message
        if sent_emails and not failed_emails:
            message = f"✅ Restocking alert emails sent successfully for {len(sent_emails)} cities: {', '.join(sent_emails)}"
            success = True
        elif sent_emails and failed_emails:
            message = f"⚠️ Partial success: Emails sent for {len(sent_emails)} cities ({', '.join(sent_emails)}). Failed for: {', '.join(failed_emails)}"
            success = True
        else:
            message = f"❌ Failed to send emails for all {len(failed_emails)} cities: {', '.join(failed_emails)}"
            success = False
        
        return jsonify({
            "success": success,
            "message": message,
            "sent_cities": sent_emails,
            "failed_cities": failed_emails
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"❌ Email system error: {str(e)}"
        })

if __name__ == '__main__':
    # Create templates directory
    os.makedirs('chat_templates', exist_ok=True)
    os.makedirs('chat_static', exist_ok=True)
    
    print("🚀 Starting Hardcoded Quick Commerce AI Chat...")
    print("🌐 Access at: http://localhost:5003")
    app.run(debug=True, host='0.0.0.0', port=5003)
