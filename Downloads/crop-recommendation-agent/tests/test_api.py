"""
Unit tests for Crop Recommendation Agent API
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint returns API info"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "Crop Recommendation Agent" in data["message"]


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["models_loaded"] == True


def test_predict_endpoint():
    """Test crop prediction endpoint"""
    test_data = {
        "N": 90,
        "P": 42,
        "K": 43,
        "temperature": 20.8,
        "humidity": 82.0,
        "ph": 6.5,
        "rainfall": 202.9
    }
    
    response = client.post("/predict", json=test_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "recommended_crop" in data
    assert "confidence" in data
    assert "top_3_crops" in data
    assert "explanation" in data
    assert data["model_used"] == "Random Forest"
    assert len(data["top_3_crops"]) == 3


def test_explain_endpoint():
    """Test explainability endpoint"""
    test_data = {
        "N": 90,
        "P": 42,
        "K": 43,
        "temperature": 20.8,
        "humidity": 82.0,
        "ph": 6.5,
        "rainfall": 202.9
    }
    
    response = client.post("/explain", json=test_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "feature_importance" in data
    assert "shap_values" in data
    assert "reasoning" in data


def test_crop_info_endpoint():
    """Test crop info endpoint"""
    response = client.get("/crop-info/rice")
    assert response.status_code == 200
    
    data = response.json()
    assert data["crop"] == "rice"
    assert "optimal_conditions" in data
    assert "market_price_per_ton" in data


def test_list_crops_endpoint():
    """Test list crops endpoint"""
    response = client.get("/crops")
    assert response.status_code == 200
    
    data = response.json()
    assert "crops" in data
    assert "count" in data
    assert data["count"] == 22


def test_profitability_endpoint():
    """Test profitability endpoint"""
    response = client.get("/profitability/rice")
    assert response.status_code == 200
    
    data = response.json()
    assert data["crop"] == "rice"
    assert "estimated_profit" in data
    assert "roi_percentage" in data


def test_invalid_crop():
    """Test error handling for invalid crop"""
    response = client.get("/crop-info/invalidcrop")
    assert response.status_code == 404


def test_predict_invalid_input():
    """Test prediction with invalid input"""
    test_data = {
        "N": -10,  # Invalid: negative value
        "P": 42,
        "K": 43,
        "temperature": 20.8,
        "humidity": 82.0,
        "ph": 6.5,
        "rainfall": 202.9
    }
    
    response = client.post("/predict", json=test_data)
    assert response.status_code == 422  # Validation error


def test_predict_missing_field():
    """Test prediction with missing field"""
    test_data = {
        "N": 90,
        "P": 42,
        # Missing K
        "temperature": 20.8,
        "humidity": 82.0,
        "ph": 6.5,
        "rainfall": 202.9
    }
    
    response = client.post("/predict", json=test_data)
    assert response.status_code == 422  # Validation error


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
