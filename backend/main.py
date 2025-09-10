from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
import os
from dotenv import load_dotenv
from typing import Optional

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(title="Weather API", description="A simple weather API using WeatherAPI.com")

# Configure CORS (allows React frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class WeatherResponse(BaseModel):
    city: str
    temperature: float
    humidity: int
    wind_speed: float
    condition: str

class ErrorResponse(BaseModel):
    error: str
    message: str

# Get API key from environment
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
WEATHER_API_BASE_URL = os.getenv("WEATHER_API_BASE_URL")

if not WEATHER_API_KEY:
    raise ValueError("WEATHER_API_KEY environment variable is required")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Weather API is running!"}

@app.get("/weather/{city}", response_model=WeatherResponse)
async def get_weather(city: str):
    """
    Get current weather data for a specified city
    """
    try:
        # Make request to WeatherAPI
        async with httpx.AsyncClient() as client:
            url = f"{WEATHER_API_BASE_URL}/current.json"
            params = {
                "key": WEATHER_API_KEY,
                "q": city,
                "aqi": "no"  # We don't need air quality data
            }
            
            response = await client.get(url, params=params)
            
            # Check if request was successful
            if response.status_code == 200:
                data = response.json()
                
                # Extract the data we need
                weather_data = WeatherResponse(
                    city=data["location"]["name"],
                    temperature=data["current"]["temp_c"],
                    humidity=data["current"]["humidity"],
                    wind_speed=data["current"]["wind_kph"],
                    condition=data["current"]["condition"]["text"]
                )
                
                return weather_data
                
            elif response.status_code == 400:
                # City not found or invalid
                raise HTTPException(
                    status_code=404,
                    detail=f"City '{city}' not found. Please check the city name."
                )
            else:
                # Other API errors
                raise HTTPException(
                    status_code=500,
                    detail="Failed to fetch weather data. Please try again later."
                )
                
    except httpx.RequestError:
        # Network/connection errors
        raise HTTPException(
            status_code=503,
            detail="Weather service is currently unavailable. Please try again later."
        )
    except Exception as e:
        # Unexpected errors
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while fetching weather data."
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)