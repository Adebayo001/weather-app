import pytest
from fastapi.testclient import TestClient
import os
import sys

# Add current directory to Python path so we can import main
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from main import app

# Create test client
client = TestClient(app)

def test_health_check():
    """Test that the API is running"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Weather API is running!"}

def test_weather_endpoint_exists():
    """Test that weather endpoint exists and returns a response"""
    response = client.get("/weather/London")
    
    # We just check that we get SOME response (not 404)
    # Could be 200 (success) or error codes like 500/503 (API issues)
    assert response.status_code != 404  # Endpoint exists
    
    # If it's an error, make sure it returns proper JSON error format
    if response.status_code != 200:
        json_response = response.json()
        assert "detail" in json_response  # FastAPI error format

def test_weather_endpoint_with_invalid_city():
    """Test weather endpoint with clearly invalid city"""
    response = client.get("/weather/NonExistentCity12345XYZ")
    
    # Should get some kind of error response, not crash
    assert response.status_code in [404, 500, 503]  # Some error, not crash
    
    # Should return JSON error
    json_response = response.json()
    assert "detail" in json_response