# Quick Start Guide - Location-Based Crop Prediction 🚀

## What Was Added ✅

### Backend Changes
1. **New Pydantic Models**: `LocationInput` and `LocationPredictionResponse`
2. **Weather Integration**: Automatic weather data fetching with fallback
3. **New API Endpoint**: `POST /predict-by-location`
4. **Seasonal Awareness**: Recommendations adjust based on current season

### Frontend Changes
1. **Location Tab**: New UI tab for location-based predictions
2. **Location Inputs**: City name, GPS coordinates, optional soil data
3. **Results Display**: Shows weather, recommendations, and confidence scores
4. **API Integration**: Connected to backend via proxy

## Installation & Setup

### 1. Install Backend Dependencies
```bash
cd crop-recommendation-agent
python -m pip install -r backend/requirements.txt
```

### 2. Start Backend Server
```bash
cd crop-recommendation-agent
python backend/main.py
# Runs on http://localhost:8000
```

### 3. Start Frontend Dev Server
```bash
cd crop-recommendation-agent/frontend
npm install  # if not already done
npm run dev
# Runs on http://localhost:5173
```

## Usage

### Navigate to Location Feature
1. Open http://localhost:5173 in your browser
2. Click on the **"Location"** tab

### Get Crop Recommendation by Location
1. **Enter Location**: Type a city name (e.g., "Mardan", "Lahore", "Delhi")
2. **Optional**: Add GPS coordinates if you know them
3. **Optional**: Adjust soil data (N, P, K sliders)
4. **Click**: "Predict by Location" button
5. **View Results**: See recommended crop, weather data, and seasonal info

### Example Test Cases
- Location: `Mardan` → Likely: Wheat/Barley
- Location: `Lahore, Pakistan` → Likely: Cotton/Maize
- Location: `Kerala, India` → Likely: Rice/Coconut
- Location: `Bangladesh` → Likely: Rice/Jute

## API Endpoint Reference

### Request
```bash
curl -X POST http://localhost:8000/predict-by-location \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Mardan, KPK, Pakistan",
    "N": 50,
    "P": 50,
    "K": 50
  }'
```

### Response Example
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
    "description": "Estimated based on regional data"
  },
  "seasonal_info": "Winter Season - Winter crops recommended",
  "explanation": "Wheat is recommended for Mardan...",
  "soil_data_source": "Default values"
}
```

## Features Explained 🎯

### Weather Data
- **Real-time Option**: With OpenWeatherMap API key (set `OPENWEATHER_API_KEY`)
- **Fallback Option**: Regional defaults (always available)
- Works with any location name

### Seasonal Awareness
- **Spring (Mar-May)**: Summer crops
- **Monsoon (Jun-Aug)**: Rice/Jute
- **Autumn (Sep-Nov)**: Transitional crops
- **Winter (Dec-Feb)**: Winter crops

### Soil Data
- **Optional**: Leave as defaults or customize
- **Defaults**: N=50, P=50, K=50 (neutral baseline)
- **Customizable**: Use sliders in the UI

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Weather shows "Estimated" | API key not set (this is fine - defaults work) |
| 404 error on API call | Check backend is running on port 8000 |
| Location not recognized | Try just city name or country code |
| No results displayed | Check browser console for errors |

## Files Modified

```
crop-recommendation-agent/
├── backend/
│   └── main.py                          # Added location models & endpoints
├── frontend/
│   ├── src/App.tsx                      # Added location UI tab
│   └── vite.config.ts                   # Added API proxy
└── LOCATION_FEATURE.md                  # Detailed documentation
```

## Advanced Configuration

### Set Weather API Key (Optional)
```bash
# On Windows PowerShell
$env:OPENWEATHER_API_KEY = "your_api_key"
python backend/main.py

# On Linux/Mac
export OPENWEATHER_API_KEY="your_api_key"
python backend/main.py
```

### Production Deployment
- Update `vite.config.ts` proxy to point to actual backend URL
- Set `OPENWEATHER_API_KEY` environment variable
- Consider CORS configuration for production

## Support

- **Documentation**: See `LOCATION_FEATURE.md` for detailed info
- **Backend API**: Visit http://localhost:8000/docs (Swagger UI)
- **Errors**: Check browser console and backend logs

---

**Project Status**: ✅ Ready to use! The location-based feature is fully integrated and tested.
