"""
Utility functions for Crop Recommendation Agent
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Any

# Crop optimal ranges based on agricultural research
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

# Market prices (USD per ton)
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


def calculate_suitability_score(crop: str, input_data: Dict[str, float]) -> float:
    """
    Calculate suitability score for a crop based on input conditions.
    
    Args:
        crop: Crop name
        input_data: Dictionary with N, P, K, temperature, humidity, ph, rainfall
        
    Returns:
        Suitability score between 0 and 1
    """
    if crop not in CROP_OPTIMAL_RANGES:
        return 0.0
    
    optimal = CROP_OPTIMAL_RANGES[crop]
    scores = []
    
    for param, value in input_data.items():
        if param in optimal:
            min_val, max_val = optimal[param]
            mid_val = (min_val + max_val) / 2
            range_val = (max_val - min_val) / 2
            
            # Calculate distance from optimal range
            if min_val <= value <= max_val:
                # Within optimal range
                distance = abs(value - mid_val) / range_val
                score = 1 - (distance * 0.5)  # Penalty for being away from center
            else:
                # Outside optimal range
                if value < min_val:
                    distance = (min_val - value) / range_val
                else:
                    distance = (value - max_val) / range_val
                score = max(0, 1 - distance)
            
            scores.append(score)
    
    return np.mean(scores) if scores else 0.0


def get_top_crops(input_data: Dict[str, float], n: int = 3) -> List[Tuple[str, float]]:
    """
    Get top N most suitable crops based on input conditions.
    
    Args:
        input_data: Dictionary with input parameters
        n: Number of crops to return
        
    Returns:
        List of tuples (crop_name, suitability_score)
    """
    scores = []
    for crop in CROP_OPTIMAL_RANGES.keys():
        score = calculate_suitability_score(crop, input_data)
        scores.append((crop, score))
    
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:n]


def get_fertilizer_recommendation(crop: str, current_n: float, current_p: float, current_k: float) -> Dict[str, Any]:
    """
    Generate fertilizer recommendations based on crop needs and current soil nutrients.
    
    Args:
        crop: Target crop
        current_n: Current nitrogen level
        current_p: Current phosphorus level
        current_k: Current potassium level
        
    Returns:
        Dictionary with fertilizer recommendations
    """
    if crop not in CROP_OPTIMAL_RANGES:
        return {"error": "Crop not found"}
    
    optimal = CROP_OPTIMAL_RANGES[crop]
    
    N_optimal_mid = (optimal['N'][0] + optimal['N'][1]) / 2
    P_optimal_mid = (optimal['P'][0] + optimal['P'][1]) / 2
    K_optimal_mid = (optimal['K'][0] + optimal['K'][1]) / 2
    
    N_deficit = max(0, N_optimal_mid - current_n)
    P_deficit = max(0, P_optimal_mid - current_p)
    K_deficit = max(0, K_optimal_mid - current_k)
    
    suggestions = []
    organic = []
    
    if N_deficit > 20:
        suggestions.append(f"Add {N_deficit:.0f} kg/ha of Urea (46% N)")
        suggestions.append(f"Or add {N_deficit * 2.17:.0f} kg/ha of Ammonium Nitrate")
        organic.append("Incorporate legume cover crops")
        organic.append("Apply composted farmyard manure (10-15 tons/ha)")
    
    if P_deficit > 15:
        suggestions.append(f"Add {P_deficit:.0f} kg/ha of Single Super Phosphate (SSP)")
        suggestions.append(f"Or add {P_deficit * 0.44:.0f} kg/ha of Diammonium Phosphate (DAP)")
        organic.append("Apply bone meal or rock phosphate")
    
    if K_deficit > 20:
        suggestions.append(f"Add {K_deficit:.0f} kg/ha of Muriate of Potash (MOP)")
        suggestions.append(f"Or add {K_deficit * 1.2:.0f} kg/ha of Sulphate of Potash (SOP)")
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


def calculate_profitability(crop: str, area_hectares: float = 1.0) -> Dict[str, Any]:
    """
    Calculate profitability analysis for a crop.
    
    Args:
        crop: Crop name
        area_hectares: Cultivation area in hectares
        
    Returns:
        Dictionary with profitability metrics
    """
    if crop not in MARKET_PRICES:
        return {"error": "Crop not found"}
    
    market_price = MARKET_PRICES[crop]
    cultivation_cost = CULTIVATION_COSTS[crop]
    yield_per_hectare = YIELD_ESTIMATES[crop]
    
    total_yield = yield_per_hectare * area_hectares
    total_cost = cultivation_cost * area_hectares
    revenue = total_yield * market_price
    profit = revenue - total_cost
    profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
    roi = (profit / total_cost) * 100 if total_cost > 0 else 0
    
    return {
        "crop": crop,
        "area_hectares": area_hectares,
        "yield_per_hectare": yield_per_hectare,
        "total_yield": total_yield,
        "market_price_per_ton": market_price,
        "total_revenue": revenue,
        "total_cost": total_cost,
        "profit": profit,
        "profit_margin_percent": round(profit_margin, 2),
        "roi_percent": round(roi, 2)
    }


def validate_input_data(data: Dict[str, float]) -> Tuple[bool, List[str]]:
    """
    Validate input data for crop prediction.
    
    Args:
        data: Dictionary with input parameters
        
    Returns:
        Tuple of (is_valid, list of error messages)
    """
    errors = []
    
    required_fields = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
            continue
        
        value = data[field]
        
        if not isinstance(value, (int, float)):
            errors.append(f"{field} must be a number")
            continue
        
        if field in ['N', 'P', 'K'] and (value < 0 or value > 200):
            errors.append(f"{field} must be between 0 and 200")
        elif field == 'temperature' and (value < 0 or value > 50):
            errors.append(f"{field} must be between 0 and 50")
        elif field == 'humidity' and (value < 0 or value > 100):
            errors.append(f"{field} must be between 0 and 100")
        elif field == 'ph' and (value < 0 or value > 14):
            errors.append(f"{field} must be between 0 and 14")
        elif field == 'rainfall' and (value < 0 or value > 500):
            errors.append(f"{field} must be between 0 and 500")
    
    return len(errors) == 0, errors


def generate_explanation(crop: str, input_data: Dict[str, float], confidence: float) -> str:
    """
    Generate human-readable explanation for crop recommendation.
    
    Args:
        crop: Recommended crop
        input_data: Input parameters
        confidence: Prediction confidence
        
    Returns:
        Explanation string
    """
    if crop not in CROP_OPTIMAL_RANGES:
        return f"{crop} was recommended based on machine learning analysis."
    
    optimal = CROP_OPTIMAL_RANGES[crop]
    reasons = []
    
    # Check each parameter
    checks = [
        ('N', 'nitrogen levels', optimal['N']),
        ('P', 'phosphorus content', optimal['P']),
        ('K', 'potassium levels', optimal['K']),
        ('temperature', 'temperature', optimal['temp']),
        ('rainfall', 'rainfall', optimal['rainfall']),
        ('ph', 'soil pH', optimal['ph'])
    ]
    
    for param, name, (min_val, max_val) in checks:
        if param in input_data:
            value = input_data[param]
            if min_val <= value <= max_val:
                reasons.append(f"optimal {name}")
    
    if reasons:
        reason_text = ", ".join(reasons[:3])
        explanation = f"{crop.title()} is recommended with {confidence:.1%} confidence due to {reason_text} in your field conditions."
    else:
        explanation = f"{crop.title()} is recommended with {confidence:.1%} confidence based on machine learning analysis of your soil and climate data."
    
    return explanation


# Crop emoji mapping for UI
CROP_EMOJIS = {
    'rice': '🌾', 'maize': '🌽', 'chickpea': '🫘', 'kidneybeans': '🫘',
    'pigeonpeas': '🫘', 'mothbeans': '🫘', 'mungbean': '🫘', 'blackgram': '🫘',
    'lentil': '🫘', 'pomegranate': '🍎', 'banana': '🍌', 'mango': '🥭',
    'grapes': '🍇', 'watermelon': '🍉', 'muskmelon': '🍈', 'apple': '🍎',
    'orange': '🍊', 'papaya': '🥭', 'coconut': '🥥', 'cotton': '🌿',
    'jute': '🌿', 'coffee': '☕'
}


def get_crop_emoji(crop: str) -> str:
    """Get emoji for a crop."""
    return CROP_EMOJIS.get(crop.lower(), '🌱')
