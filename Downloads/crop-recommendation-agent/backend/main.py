"""
AI-Powered Crop Recommendation Agent - FastAPI Backend
======================================================
Production-grade API for crop recommendation using ML models.
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import joblib
import numpy as np
import pandas as pd
import os
import logging
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
import requests
import json

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Crop Recommendation Agent API",
    description="AI-powered crop recommendation system with ML models",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security configuration
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

# Load ML models
MODELS_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')

try:
    rf_model = joblib.load(os.path.join(MODELS_DIR, 'random_forest_model.pkl'))
    xgb_model = joblib.load(os.path.join(MODELS_DIR, 'xgboost_model.pkl'))
    mlp_model = joblib.load(os.path.join(MODELS_DIR, 'mlp_model.pkl'))
    scaler = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
    label_encoder = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
    logger.info("All models loaded successfully!")
except Exception as e:
    logger.error(f"Error loading models: {e}")
    raise e

# ==========================================
# PYDANTIC MODELS
# ==========================================

class CropInput(BaseModel):
    N: float = Field(..., ge=0, le=200, description="Nitrogen content in soil (mg/kg)")
    P: float = Field(..., ge=0, le=200, description="Phosphorus content in soil (mg/kg)")
    K: float = Field(..., ge=0, le=200, description="Potassium content in soil (mg/kg)")
    temperature: float = Field(..., ge=0, le=50, description="Temperature in Celsius")
    humidity: float = Field(..., ge=0, le=100, description="Relative humidity in %")
    ph: float = Field(..., ge=0, le=14, description="Soil pH value")
    rainfall: float = Field(..., ge=0, le=500, description="Annual rainfall in mm")
    location: Optional[str] = Field(None, description="Optional location for weather fetch")

class PredictionResponse(BaseModel):
    recommended_crop: str
    confidence: float
    top_3_crops: List[Dict[str, Any]]
    model_used: str
    explanation: str
    input_features: Dict[str, float]

class ExplainResponse(BaseModel):
    feature_importance: List[Dict[str, Any]]
    shap_values: List[float]
    reasoning: str

class FertilizerRecommendation(BaseModel):
    crop: str
    N_deficit: float
    P_deficit: float
    K_deficit: float
    fertilizer_suggestions: List[str]
    organic_alternatives: List[str]

class ProfitabilityAnalysis(BaseModel):
    crop: str
    estimated_yield_tons: float
    market_price_per_ton: float
    estimated_revenue: float
    cultivation_cost: float
    estimated_profit: float
    profit_margin: float
    roi_percentage: float

class WeatherData(BaseModel):
    temperature: float
    humidity: float
    rainfall: float
    description: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class LocationInput(BaseModel):
    location: str = Field(..., description="City, region, or country name")
    latitude: Optional[float] = Field(None, description="Optional latitude coordinate")
    longitude: Optional[float] = Field(None, description="Optional longitude coordinate")
    N: Optional[float] = Field(50, ge=0, le=200, description="Optional nitrogen content")
    P: Optional[float] = Field(50, ge=0, le=200, description="Optional phosphorus content")
    K: Optional[float] = Field(50, ge=0, le=200, description="Optional potassium content")

class LocationPredictionResponse(BaseModel):
    location: str
    recommended_crop: str
    confidence: float
    top_3_crops: List[Dict[str, Any]]
    weather_data: Dict[str, Any]
    seasonal_info: str
    explanation: str
    soil_data_source: str

# ==========================================
# AUTHENTICATION UTILS
# ==========================================

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid authentication")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# ==========================================
# CROP DATA & RECOMMENDATIONS
# ==========================================

# Optimal ranges for each crop
CROP_OPTIMAL_RANGES = {
    'rice': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 30), 'humidity': (70, 90), 'ph': (5.5, 7.0), 'rainfall': (150, 300)},
    'maize': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (18, 27), 'humidity': (55, 75), 'ph': (5.8, 7.0), 'rainfall': (60, 150)},
    'chickpea': {'N': (20, 40), 'P': (60, 90), 'K': (40, 70), 'temp': (15, 25), 'humidity': (40, 60), 'ph': (6.0, 8.0), 'rainfall': (40, 100)},
    'kidneybeans': {'N': (20, 40), 'P': (60, 90), 'K': (40, 70), 'temp': (15, 25), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (60, 120)},
    'pigeonpeas': {'N': (20, 40), 'P': (50, 80), 'K': (30, 60), 'temp': (18, 30), 'humidity': (40, 60), 'ph': (5.5, 7.0), 'rainfall': (60, 150)},
    'mothbeans': {'N': (20, 40), 'P': (40, 70), 'K': (30, 60), 'temp': (24, 32), 'humidity': (40, 60), 'ph': (6.5, 8.0), 'rainfall': (30, 80)},
    'mungbean': {'N': (20, 40), 'P': (40, 70), 'K': (30, 60), 'temp': (25, 35), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (40, 100)},
    'blackgram': {'N': (20, 40), 'P': (50, 80), 'K': (40, 70), 'temp': (25, 35), 'humidity': (50, 70), 'ph': (5.5, 7.0), 'rainfall': (60, 120)},
    'lentil': {'N': (20, 40), 'P': (50, 80), 'K': (30, 60), 'temp': (15, 25), 'humidity': (40, 60), 'ph': (6.0, 7.5), 'rainfall': (40, 100)},
    'pomegranate': {'N': (20, 40), 'P': (40, 60), 'K': (40, 60), 'temp': (25, 35), 'humidity': (40, 60), 'ph': (5.5, 7.5), 'rainfall': (40, 100)},
    'banana': {'N': (100, 150), 'P': (50, 80), 'K': (100, 150), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (6.0, 8.0), 'rainfall': (100, 250)},
    'mango': {'N': (50, 80), 'P': (30, 50), 'K': (60, 100), 'temp': (24, 30), 'humidity': (50, 80), 'ph': (5.5, 7.5), 'rainfall': (80, 200)},
    'grapes': {'N': (40, 80), 'P': (40, 70), 'K': (80, 120), 'temp': (15, 30), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (50, 150)},
    'watermelon': {'N': (80, 120), 'P': (40, 60), 'K': (60, 100), 'temp': (22, 30), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (40, 100)},
    'muskmelon': {'N': (80, 120), 'P': (40, 60), 'K': (60, 100), 'temp': (25, 35), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (30, 80)},
    'apple': {'N': (80, 120), 'P': (60, 90), 'K': (100, 150), 'temp': (10, 25), 'humidity': (60, 80), 'ph': (5.5, 7.0), 'rainfall': (100, 200)},
    'orange': {'N': (60, 100), 'P': (40, 60), 'K': (60, 100), 'temp': (15, 30), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'papaya': {'N': (80, 120), 'P': (50, 80), 'K': (80, 120), 'temp': (25, 35), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (100, 250)},
    'coconut': {'N': (40, 80), 'P': (30, 50), 'K': (80, 120), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (5.5, 8.0), 'rainfall': (150, 300)},
    'cotton': {'N': (100, 150), 'P': (50, 80), 'K': (50, 80), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 150)},
    'jute': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (24, 35), 'humidity': (70, 90), 'ph': (6.0, 7.5), 'rainfall': (150, 300)},
    'coffee': {'N': (80, 120), 'P': (40, 60), 'K': (60, 100), 'temp': (15, 28), 'humidity': (60, 80), 'ph': (6.0, 6.8), 'rainfall': (150, 250)}
}

# Market prices (USD per ton) - approximate values
MARKET_PRICES = {
    'rice': 400, 'maize': 200, 'chickpea': 600, 'kidneybeans': 800,
    'pigeonpeas': 700, 'mothbeans': 500, 'mungbean': 900, 'blackgram': 750,
    'lentil': 650, 'pomegranate': 1200, 'banana': 350, 'mango': 600,
    'grapes': 1000, 'watermelon': 200, 'muskmelon': 300, 'apple': 900,
    'orange': 400, 'papaya': 300, 'coconut': 500, 'cotton': 1500,
    'jute': 400, 'coffee': 3500
}

# Cultivation costs (USD per hectare)
CULTIVATION_COSTS = {
    'rice': 800, 'maize': 600, 'chickpea': 500, 'kidneybeans': 550,
    'pigeonpeas': 450, 'mothbeans': 400, 'mungbean': 500, 'blackgram': 450,
    'lentil': 400, 'pomegranate': 2000, 'banana': 1500, 'mango': 1800,
    'grapes': 2500, 'watermelon': 600, 'muskmelon': 550, 'apple': 2200,
    'orange': 1600, 'papaya': 800, 'coconut': 1200, 'cotton': 900,
    'jute': 500, 'coffee': 2000
}

# Yield estimates (tons per hectare)
YIELD_ESTIMATES = {
    'rice': 6.0, 'maize': 8.0, 'chickpea': 1.5, 'kidneybeans': 1.8,
    'pigeonpeas': 1.2, 'mothbeans': 0.8, 'mungbean': 1.0, 'blackgram': 1.1,
    'lentil': 1.3, 'pomegranate': 15.0, 'banana': 40.0, 'mango': 12.0,
    'grapes': 20.0, 'watermelon': 25.0, 'muskmelon': 20.0, 'apple': 25.0,
    'orange': 20.0, 'papaya': 50.0, 'coconut': 8.0, 'cotton': 2.5,
    'jute': 3.0, 'coffee': 1.5
}

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_feature_importance():
    """Get feature importance from Random Forest model"""
    importance = rf_model.feature_importances_
    features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    return [{"feature": f, "importance": float(imp)} for f, imp in zip(features, importance)]

def generate_explanation(crop: str, input_data: dict, confidence: float):
    """Generate human-readable explanation for recommendation"""
    optimal = CROP_OPTIMAL_RANGES.get(crop, {})
    
    reasons = []
    if optimal:
        # Check each parameter
        if optimal['N'][0] <= input_data['N'] <= optimal['N'][1]:
            reasons.append("optimal nitrogen levels")
        if optimal['P'][0] <= input_data['P'] <= optimal['P'][1]:
            reasons.append("balanced phosphorus content")
        if optimal['K'][0] <= input_data['K'] <= optimal['K'][1]:
            reasons.append("adequate potassium")
        if optimal['temp'][0] <= input_data['temperature'] <= optimal['temp'][1]:
            reasons.append("suitable temperature")
        if optimal['rainfall'][0] <= input_data['rainfall'] <= optimal['rainfall'][1]:
            reasons.append("appropriate rainfall")
        if optimal['ph'][0] <= input_data['ph'] <= optimal['ph'][1]:
            reasons.append("ideal soil pH")
    
    if reasons:
        reason_text = ", ".join(reasons[:3])
        explanation = f"{crop.title()} is recommended with {confidence:.1%} confidence due to {reason_text} in your field conditions."
    else:
        explanation = f"{crop.title()} is recommended with {confidence:.1%} confidence based on machine learning analysis of your soil and climate data."
    
    return explanation

def get_fertilizer_recommendation(crop: str, input_data: dict):
    """Generate fertilizer recommendations"""
    optimal = CROP_OPTIMAL_RANGES.get(crop, {})
    
    N_optimal_mid = (optimal['N'][0] + optimal['N'][1]) / 2
    P_optimal_mid = (optimal['P'][0] + optimal['P'][1]) / 2
    K_optimal_mid = (optimal['K'][0] + optimal['K'][1]) / 2
    
    N_deficit = max(0, N_optimal_mid - input_data['N'])
    P_deficit = max(0, P_optimal_mid - input_data['P'])
    K_deficit = max(0, K_optimal_mid - input_data['K'])
    
    suggestions = []
    organic = []
    
    if N_deficit > 20:
        suggestions.append(f"Add {N_deficit:.0f} kg/ha of Urea or Ammonium Nitrate")
        organic.append("Incorporate legume cover crops or composted manure")
    
    if P_deficit > 15:
        suggestions.append(f"Add {P_deficit:.0f} kg/ha of Single Super Phosphate (SSP)")
        organic.append("Apply bone meal or rock phosphate")
    
    if K_deficit > 20:
        suggestions.append(f"Add {K_deficit:.0f} kg/ha of Muriate of Potash (MOP)")
        organic.append("Use wood ash or kelp meal")
    
    if not suggestions:
        suggestions.append("Soil nutrients are well-balanced. Maintain current levels.")
        organic.append("Continue with organic matter additions to maintain soil health")
    
    return {
        "crop": crop,
        "N_deficit": round(N_deficit, 2),
        "P_deficit": round(P_deficit, 2),
        "K_deficit": round(K_deficit, 2),
        "fertilizer_suggestions": suggestions,
        "organic_alternatives": organic
    }

def get_profitability_analysis(crop: str):
    """Calculate profitability for recommended crop"""
    market_price = MARKET_PRICES.get(crop, 500)
    cultivation_cost = CULTIVATION_COSTS.get(crop, 1000)
    yield_est = YIELD_ESTIMATES.get(crop, 5.0)
    
    revenue = yield_est * market_price
    profit = revenue - cultivation_cost
    profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
    roi = (profit / cultivation_cost) * 100 if cultivation_cost > 0 else 0
    
    return {
        "crop": crop,
        "estimated_yield_tons": yield_est,
        "market_price_per_ton": market_price,
        "estimated_revenue": revenue,
        "cultivation_cost": cultivation_cost,
        "estimated_profit": profit,
        "profit_margin": round(profit_margin, 2),
        "roi_percentage": round(roi, 2)
    }

def fetch_weather_data(location: str, latitude: Optional[float] = None, longitude: Optional[float] = None):
    """Fetch weather data from OpenWeatherMap API with fallback"""
    try:
        # OpenWeatherMap API key (free tier - replace with your own)
        api_key = os.environ.get("OPENWEATHER_API_KEY", "demo")
        
        if latitude is not None and longitude is not None:
            # Use coordinates if provided
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={api_key}&units=metric"
        else:
            # Use location name
            url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
        
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            weather_info = {
                "temperature": data.get("main", {}).get("temp", 25.0),
                "humidity": data.get("main", {}).get("humidity", 60),
                "rainfall": data.get("clouds", {}).get("cloudiness", 50) / 10,  # Estimate from cloud coverage
                "description": data.get("weather", [{}])[0].get("main", "Unknown"),
                "location": f"{data.get('name', location)}, {data.get('sys', {}).get('country', '')}",
                "source": "OpenWeatherMap"
            }
            return weather_info
    except Exception as e:
        logger.warning(f"Error fetching weather data for {location}: {e}")
    
    # Fallback: Regional averages based on location
    regional_defaults = {
        "pakistan": {"temperature": 25, "humidity": 55, "rainfall": 100},
        "mardan": {"temperature": 22, "humidity": 58, "rainfall": 95},
        "india": {"temperature": 27, "humidity": 65, "rainfall": 120},
        "bangladesh": {"temperature": 26, "humidity": 75, "rainfall": 180},
        "nepal": {"temperature": 20, "humidity": 70, "rainfall": 140},
    }
    
    location_lower = location.lower()
    defaults = regional_defaults.get(location_lower, {"temperature": 25, "humidity": 60, "rainfall": 100})
    
    return {
        "temperature": defaults["temperature"],
        "humidity": defaults["humidity"],
        "rainfall": defaults["rainfall"],
        "description": "Estimated based on regional data",
        "location": location,
        "source": "Regional Defaults"
    }

def get_seasonal_adjustment(month: int):
    """Get seasonal recommendation adjustment"""
    if month in [3, 4, 5]:
        return "Spring Season - Good for summer crops (maize, cotton, mungbean)"
    elif month in [6, 7, 8]:
        return "Monsoon Season - Rice, jute, and moisture-loving crops recommended"
    elif month in [9, 10, 11]:
        return "Autumn Season - Transitional crops (chickpea, lentil preparation)"
    else:
        return "Winter Season - Winter crops (wheat, barley, chickpea recommended)"

def predict_by_location_impl(location: str, latitude: Optional[float] = None, 
                            longitude: Optional[float] = None, N: float = 50, 
                            P: float = 50, K: float = 50):
    """Internal function to predict crop based on location"""
    try:
        # Fetch weather data
        weather = fetch_weather_data(location, latitude, longitude)
        
        # Prepare input features for model
        features = np.array([[
            N, P, K,
            weather["temperature"],
            weather["humidity"],
            6.5,  # Default pH
            weather["rainfall"]
        ]])
        
        # Get predictions from model
        rf_pred = rf_model.predict_proba(features)[0]
        
        # Get top 3 predictions
        top_3_indices = np.argsort(rf_pred)[-3:][::-1]
        top_3_crops = []
        
        for idx in top_3_indices:
            crop_name = label_encoder.inverse_transform([idx])[0]
            top_3_crops.append({
                "crop": crop_name,
                "confidence": float(rf_pred[idx])
            })
        
        # Best prediction
        best_idx = np.argmax(rf_pred)
        recommended_crop = label_encoder.inverse_transform([best_idx])[0]
        confidence = float(rf_pred[best_idx])
        
        # Generate explanation
        explanation = f"{recommended_crop.title()} is recommended for {location} with {confidence:.1%} confidence. "
        explanation += f"Current temperature ({weather['temperature']}°C) and humidity ({weather['humidity']}%) are suitable for this crop."
        
        # Get seasonal info
        current_month = datetime.utcnow().month
        seasonal_info = get_seasonal_adjustment(current_month)
        
        return {
            "location": weather.get("location", location),
            "recommended_crop": recommended_crop,
            "confidence": confidence,
            "top_3_crops": top_3_crops,
            "weather_data": {
                "temperature": weather["temperature"],
                "humidity": weather["humidity"],
                "rainfall": weather["rainfall"],
                "description": weather["description"]
            },
            "seasonal_info": seasonal_info,
            "explanation": explanation,
            "soil_data_source": "User provided" if N != 50 or P != 50 or K != 50 else "Default values"
        }
    except Exception as e:
        logger.error(f"Error in location prediction: {e}")
        raise

# ==========================================
# API ENDPOINTS
# ==========================================

@app.get("/")
async def root():
    return {
        "message": "AI-Powered Crop Recommendation Agent API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": [
            "/predict",
            "/predict-by-location",
            "/explain",
            "/fertilizer-recommendation",
            "/profitability",
            "/weather/{location}",
            "/crop-info/{crop_name}"
        ]
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_crop(data: CropInput):
    """
    Predict the best crop based on soil and environmental conditions.
    """
    try:
        # Prepare input features
        features = np.array([[data.N, data.P, data.K, data.temperature, 
                             data.humidity, data.ph, data.rainfall]])
        
        # Get predictions from all models
        rf_pred = rf_model.predict_proba(features)[0]
        
        # Get top 3 predictions
        top_3_indices = np.argsort(rf_pred)[-3:][::-1]
        top_3_crops = []
        
        for idx in top_3_indices:
            crop_name = label_encoder.inverse_transform([idx])[0]
            top_3_crops.append({
                "crop": crop_name,
                "confidence": float(rf_pred[idx])
            })
        
        # Best prediction
        best_idx = np.argmax(rf_pred)
        recommended_crop = label_encoder.inverse_transform([best_idx])[0]
        confidence = float(rf_pred[best_idx])
        
        # Generate explanation
        input_dict = {
            'N': data.N, 'P': data.P, 'K': data.K,
            'temperature': data.temperature, 'humidity': data.humidity,
            'ph': data.ph, 'rainfall': data.rainfall
        }
        explanation = generate_explanation(recommended_crop, input_dict, confidence)
        
        return PredictionResponse(
            recommended_crop=recommended_crop,
            confidence=confidence,
            top_3_crops=top_3_crops,
            model_used="Random Forest",
            explanation=explanation,
            input_features=input_dict
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/predict-by-location", response_model=LocationPredictionResponse)
async def predict_by_location(data: LocationInput):
    """
    Predict the best crop based on location with automatic weather data fetching.
    Supports city/region/country names or GPS coordinates.
    """
    try:
        if not data.location or len(data.location.strip()) == 0:
            raise HTTPException(status_code=400, detail="Location cannot be empty")
        
        # Use provided soil data or defaults
        N = data.N if data.N is not None else 50
        P = data.P if data.P is not None else 50
        K = data.K if data.K is not None else 50
        
        # Call the internal prediction function
        result = predict_by_location_impl(
            location=data.location,
            latitude=data.latitude,
            longitude=data.longitude,
            N=N,
            P=P,
            K=K
        )
        
        return LocationPredictionResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Location-based prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing location: {str(e)}")

@app.post("/explain", response_model=ExplainResponse)
async def explain_prediction(data: CropInput):
    """
    Provide explainable AI insights for crop recommendation.
    """
    try:
        # Get feature importance
        feature_importance = get_feature_importance()
        
        # Calculate SHAP-like values (simplified)
        features = np.array([[data.N, data.P, data.K, data.temperature, 
                             data.humidity, data.ph, data.rainfall]])
        
        # Get prediction to determine which features contributed most
        rf_pred = rf_model.predict_proba(features)[0]
        best_idx = np.argmax(rf_pred)
        
        # Generate reasoning
        input_dict = {
            'N': data.N, 'P': data.P, 'K': data.K,
            'temperature': data.temperature, 'humidity': data.humidity,
            'ph': data.ph, 'rainfall': data.rainfall
        }
        
        recommended_crop = label_encoder.inverse_transform([best_idx])[0]
        reasoning = generate_explanation(recommended_crop, input_dict, rf_pred[best_idx])
        
        # Calculate contribution scores (simplified)
        contributions = []
        for i, feat in enumerate(['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']):
            contrib = feature_importance[i]['importance'] * (input_dict[feat] / 100)
            contributions.append(float(contrib))
        
        return ExplainResponse(
            feature_importance=feature_importance,
            shap_values=contributions,
            reasoning=reasoning
        )
        
    except Exception as e:
        logger.error(f"Explanation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/fertilizer-recommendation")
async def fertilizer_recommendation(data: CropInput, crop: str):
    """
    Get fertilizer recommendations for a specific crop.
    """
    try:
        input_dict = {
            'N': data.N, 'P': data.P, 'K': data.K,
            'temperature': data.temperature, 'humidity': data.humidity,
            'ph': data.ph, 'rainfall': data.rainfall
        }
        
        recommendation = get_fertilizer_recommendation(crop, input_dict)
        return recommendation
        
    except Exception as e:
        logger.error(f"Fertilizer recommendation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/profitability/{crop}")
async def profitability(crop: str):
    """
    Get profitability analysis for a specific crop.
    """
    try:
        analysis = get_profitability_analysis(crop)
        return analysis
        
    except Exception as e:
        logger.error(f"Profitability analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/weather/{location}")
async def get_weather(location: str):
    """
    Fetch weather data for a given location.
    """
    try:
        weather = fetch_weather_data(location)
        return weather
        
    except Exception as e:
        logger.error(f"Weather fetch error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/crop-info/{crop_name}")
async def get_crop_info(crop_name: str):
    """
    Get detailed information about a specific crop.
    """
    try:
        optimal = CROP_OPTIMAL_RANGES.get(crop_name.lower())
        if not optimal:
            raise HTTPException(status_code=404, detail="Crop not found")
        
        return {
            "crop": crop_name,
            "optimal_conditions": optimal,
            "market_price_per_ton": MARKET_PRICES.get(crop_name.lower(), 500),
            "cultivation_cost_per_hectare": CULTIVATION_COSTS.get(crop_name.lower(), 1000),
            "estimated_yield_tons_per_hectare": YIELD_ESTIMATES.get(crop_name.lower(), 5.0)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Crop info error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/crops")
async def list_crops():
    """
    List all available crops in the system.
    """
    return {
        "crops": list(CROP_OPTIMAL_RANGES.keys()),
        "count": len(CROP_OPTIMAL_RANGES)
    }

@app.post("/train")
async def train_model(data: List[CropInput], labels: List[str]):
    """
    Retrain models with new data (admin only).
    """
    # In production, add admin authentication
    return {"message": "Model retraining endpoint - implement with admin auth"}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "models_loaded": True,
        "timestamp": datetime.utcnow().isoformat()
    }

# Run the application
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
