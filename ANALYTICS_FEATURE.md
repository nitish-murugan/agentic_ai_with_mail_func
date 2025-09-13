# Dynamic Analytics Refresh Feature

## Overview

The analytics page now supports dynamic data refresh based on analysis period and stock alert threshold parameters. When these parameters change, the data is refreshed in real-time without affecting other components or requiring a full page reload.

## Features

### 🔄 Dynamic Data Refresh
- **Analysis Period**: Change from 7, 30, 60, or 90 days
- **Fixed Stock Threshold**: Uses optimal 7-day threshold for restock alerts
- **Real-time Updates**: Data refreshes without page reload
- **Loading Indicators**: Visual feedback during data fetch
- **Error Handling**: Graceful handling of API failures

### 📊 Underperforming Cities Analysis
- Analyzes city performance over selected time period
- Shows performance vs average metrics
- Provides actionable recommendations
- Updates table and statistics dynamically

### 🚨 Restock Alerts
- Configurable stock alert thresholds
- Critical, high, and medium severity alerts
- Predicted days remaining calculations
- Bulk restock actions

### 🎯 Smart Auto-refresh
- Auto-refreshes every 10 minutes
- Only refreshes when page is visible
- Pauses when user is away
- Prevents unnecessary API calls

## How It Works

### Frontend (JavaScript)
```javascript
function refreshAnalytics() {
    const days = $('#analysisDays').val();
    const threshold = $('#stockThreshold').val();
    
    // Parallel API calls for better performance
    $.get(`/api/underperforming?days=${days}`)
    $.get(`/api/restock_alerts?days_threshold=${threshold}`)
    
    // Update DOM with new data
    // Handle loading states and errors
}
```

### Backend (Flask Routes)
```python
@app.route('/api/underperforming')
def api_underperforming():
    days = int(request.args.get('days', 7))
    result = prediction_api.get_underperforming_cities(days=days)
    return jsonify(result)

@app.route('/api/restock_alerts')
def api_restock_alerts():
    days_threshold = int(request.args.get('days_threshold', 7))
    limit = int(request.args.get('limit', 20))
    result = prediction_api.get_restock_alerts(
        days_threshold=days_threshold, 
        limit=limit
    )
    return jsonify(result)
```

## Usage Instructions

### 1. Access Analytics Page
Navigate to: `http://localhost:5000/analytics`

### 2. Adjust Parameters
- **Analysis Period**: Select from dropdown (7, 30, 60, 90 days)
- **Stock Alerts**: Use fixed 7-day threshold (optimal for most scenarios)

### 3. Refresh Data
- Click "Refresh Analytics" button
- Or wait for automatic refresh (every 10 minutes)

### 4. View Updated Results
- Underperforming cities table updates
- Restock alerts refresh
- Quick stats counters update
- Success notification appears

## API Endpoints

### GET `/api/underperforming`
**Parameters:**
- `days` (optional): Analysis period in days (default: 7)

**Response:**
```json
{
    "analysis_period_days": 30,
    "total_cities_analyzed": 50,
    "average_units_sold": 1250.5,
    "underperforming_cities_count": 12,
    "underperforming_cities": [
        {
            "city_name": "CityA",
            "total_units": 800,
            "total_gmv": 45000,
            "unique_products": 25,
            "performance_vs_avg": 64.0,
            "recommendation": "Increase marketing efforts"
        }
    ]
}
```

### GET `/api/restock_alerts`
**Parameters:**
- `limit` (optional): Maximum alerts to return (default: 50)
- Note: Uses fixed 7-day threshold for optimal performance

**Response:**
```json
{
    "total_alerts": 15,
    "critical_count": 5,
    "restock_alerts": [
        {
            "product_id": 123,
            "city_name": "CityB",
            "current_stock": 50,
            "predicted_daily_demand": 25.5,
            "days_remaining": 1.96,
            "severity": "CRITICAL",
            "recommended_restock": 500
        }
    ]
}
```

## Performance Optimizations

### 1. Parallel API Calls
- Underperforming cities and restock alerts fetch simultaneously
- Reduces total loading time

### 2. Smart Auto-refresh
- Only refreshes when page is visible
- Prevents background API calls when user is away

### 3. Efficient DOM Updates
- Updates only changed elements
- Preserves user interactions (sorting, selections)

### 4. Error Handling
- Graceful degradation on API failures
- User-friendly error messages
- Retry mechanisms

### 5. Loading States
- Visual loading indicators
- Disabled buttons during refresh
- Progress feedback

## Testing

### Run Demo Script
```bash
# Start the Flask server first
python3 app.py

# In another terminal, run the demo
python3 demo_analytics.py
```

### Manual Testing
1. Open analytics page
2. Change analysis period from 30 to 7 days
3. Change stock threshold from 7 to 3 days
4. Click "Refresh Analytics"
5. Verify data updates correctly

### API Testing
```bash
# Test different analysis periods
curl "http://localhost:5000/api/underperforming?days=30"
curl "http://localhost:5000/api/underperforming?days=7"

# Test restock alerts (fixed 7-day threshold)
curl "http://localhost:5000/api/restock_alerts?limit=20"
```

## Browser Compatibility

- ✅ Chrome/Chromium 80+
- ✅ Firefox 75+
- ✅ Safari 13+
- ✅ Edge 80+

## Dependencies

### Frontend
- jQuery 3.x
- Bootstrap 5.x
- Font Awesome 5.x

### Backend
- Flask
- Pandas
- SQLite3

## Troubleshooting

### Common Issues

**1. Data not updating after refresh**
- Check browser console for JavaScript errors
- Verify API endpoints are responding
- Check network connectivity

**2. Auto-refresh not working**
- Ensure page stays visible (not minimized)
- Check browser console for errors
- Verify JavaScript is enabled

**3. API errors**
- Check Flask server logs
- Verify database connectivity
- Ensure prediction model is loaded

### Debug Mode
Enable debug logging by adding to browser console:
```javascript
// Enable verbose logging
window.analyticsDebug = true;
```

## Future Enhancements

- 📈 Real-time WebSocket updates
- 📱 Mobile-responsive design improvements
- 🎨 Custom dashboard themes
- 📧 Email alerts for critical thresholds
- 📊 Export functionality for filtered data
- 🔍 Advanced filtering options 