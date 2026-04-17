# Location-Based Crop Prediction Feature 🌍

## Overview
The location-based crop prediction feature allows users to get crop recommendations based on their geographic location, with automatic weather data fetching from OpenWeatherMap API.

## Features

### 1. **Location Input** 📍
- **City/Region/Country**: Enter location names (e.g., "Mardan, KPK, Pakistan")
- **GPS Coordinates**: Optional latitude and longitude for precise location
- **Flexible Input**: Works with country names, cities, or region names

### 2. **Automatic Weather Data** 🌦️
- **Real-time Weather**: Fetches temperature, humidity, and rainfall from OpenWeatherMap
- **Fallback System**: If API fails, uses regional default values
- **Regional Defaults**: Pre-configured data for Pakistan, India, Bangladesh, and Nepal

### 3. **Soil Data Options** 🌱
- **Optional Input**: Soil NPK values are optional
- **Default Values**: Uses sensible defaults (N=50, P=50, K=50) if not provided
- **User Customization**: Users can adjust soil values via sliders

### 4. **Seasonal Awareness** 📅
- **Month-based Recommendations**: Adjusts suggestions based on current season
- **Season Guidelines**:
  - **Spring (Mar-May)**: Summer crops (maize, cotton, mungbean)
  - **Monsoon (Jun-Aug)**: Rice, jute, moisture-loving crops
  - **Autumn (Sep-Nov)**: Transitional crops (chickpea, lentil)
  - **Winter (Dec-Feb)**: Winter crops (wheat, barley, chickpea)

### 5. **Comprehensive Results** 📊
- **Top Recommendation**: Best crop with confidence score
- **Top 3 Alternatives**: Other suitable crops with confidence levels
- **Weather Display**: Temperature, humidity, rainfall values
- **Explanation**: Reason why crop is recommended
- **Data Source**: Shows if weather is real-time or from defaults

## How to Use

### Frontend Usage

1. **Navigate to Location Tab**
   - Click on "Location" tab in the main interface

2. **Enter Location Details**
   - **Required**: Location name (city, region, or country)
   - **Optional**: Latitude and longitude for GPS precision

3. **Adjust Soil Data (Optional)**
   - Use sliders to set N, P, K values
   - Leave as defaults if soil data is unknown

4. **Click "Predict by Location"**
   - System fetches weather data
   - ML model predicts suitable crops
   - Results display automatically

5. **Review Results**
   - See recommended crop with confidence score
   - Check weather conditions
   - View top 3 alternative crops
   - Read explanation and seasonal info

## Backend API

### Endpoint
```
POST /predict-by-location
```

### Request Format
```json
{
  "location": "Mardan, KPK, Pakistan",
  "latitude": 34.2176,
  "longitude": 71.4260,
  "N": 50,
  "P": 50,
  "K": 50
}
```

### Response Format
```json
{
  "location": "Mardan, KPK, Pakistan",
  "recommended_crop": "wheat",
  "confidence": 0.92,
  "top_3_crops": [
    {"crop": "wheat", "confidence": 0.92},
    {"crop": "barley", "confidence": 0.78},
    {"crop": "chickpea", "confidence": 0.65}
  ],
  "weather_data": {
    "temperature": 22.5,
    "humidity": 58,
    "rainfall": 95,
    "description": "Partly cloudy"
  },
  "seasonal_info": "Winter Season - Winter crops (wheat, barley, chickpea recommended)",
  "explanation": "Wheat is recommended for Mardan, KPK, Pakistan with 92.0% confidence...",
  "soil_data_source": "User provided"
}
```

## Configuration

### Environment Variables
```bash
# Optional - for real OpenWeatherMap data
OPENWEATHER_API_KEY=your_api_key_here

# If not set, falls back to demo mode with regional defaults
```

### Frontend Proxy Configuration
The Vite dev server automatically proxies API calls:
- Frontend calls: `http://localhost:5173/api/predict-by-location`
- Backend receives: `http://localhost:8000/predict-by-location`

## Error Handling

### Common Scenarios

1. **Invalid Location**
   - Error: "Location cannot be empty"
   - Solution: Enter a valid location name

2. **API Connection Failure**
   - Fallback: Uses regional default values
   - Message: Shows "Estimated based on regional data"

3. **Invalid GPS Coordinates**
   - Falls back to location name-based lookup
   - Coordinates are optional

## Supported Regions

### Pre-configured Regional Defaults
- **Pakistan**: Temperature 25°C, Humidity 55%, Rainfall 100mm
- **Mardan (Pakistan)**: Temperature 22°C, Humidity 58%, Rainfall 95mm
- **India**: Temperature 27°C, Humidity 65%, Rainfall 120mm
- **Bangladesh**: Temperature 26°C, Humidity 75%, Rainfall 180mm
- **Nepal**: Temperature 20°C, Humidity 70%, Rainfall 140mm

**Note**: Any location can be entered; these are just optimized defaults for common regions.

## Technical Details

### ML Model Integration
- Uses Random Forest classifier trained on historical crop data
- Combines weather data with soil parameters
- Outputs probability scores for all crops
- Selects top 3 predictions by confidence

### Weather API
- Primary: OpenWeatherMap API (if API key provided)
- Fallback: Regional default values (always available)
- Cloud coverage → Rainfall estimation (if not directly available)

### Seasonal Adjustment
- Based on current month (UTC time)
- Returns contextual farming advice
- Not a hard filter - recommendations still based on ML model

## Testing

### Local Development
```bash
# Terminal 1: Backend
cd crop-recommendation-agent
python backend/main.py
# Runs on http://localhost:8000

# Terminal 2: Frontend
cd crop-recommendation-agent/frontend
npm run dev
# Runs on http://localhost:5173
```

### Test Cases
1. **Test with City Name**: "Mardan"
2. **Test with Full Location**: "Mardan, KPK, Pakistan"
3. **Test with Coordinates**: lat=34.2176, lon=71.4260
4. **Test with Custom Soil Data**: Adjust N, P, K sliders
5. **Test Error Handling**: Leave location empty, then enter

## Future Enhancements

- [ ] Multi-language support for location names
- [ ] Location autocomplete/suggestions
- [ ] Historical weather data trends
- [ ] Crop profitability analysis by location
- [ ] Fertilizer recommendations based on location
- [ ] Geolocation auto-detect via browser GPS

## Troubleshooting

### Weather Data Not Showing Real Values
- Check if `OPENWEATHER_API_KEY` is set
- API key must be valid for OpenWeatherMap
- Otherwise, system uses regional defaults (which is fine)

### Location Not Recognized
- Try entering just the city name: "Mardan"
- Or use country code: "Pakistan"
- OpenWeatherMap supports multiple location formats

### No Results Displayed
- Check browser console for errors
- Verify backend is running on port 8000
- Check network tab to see API response

## Files Modified

1. **Backend**
   - `backend/main.py`: Added location prediction logic

2. **Frontend**
   - `frontend/src/App.tsx`: Added location input component and API integration
   - `frontend/vite.config.ts`: Added API proxy configuration

## Compatibility

- ✅ Works with existing soil-based predictions
- ✅ Doesn't modify existing endpoints
- ✅ Backward compatible with current frontend
- ✅ Can be used alongside manual input feature
