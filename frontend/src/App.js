import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [city, setCity] = useState('');
  const [weatherData, setWeatherData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const API_BASE_URL = 'http://localhost:8000';

  const fetchWeather = async () => {
    // Don't search if city is empty
    if (!city.trim()) {
      setError('Please enter a city name');
      return;
    }

    setLoading(true);
    setError('');
    setWeatherData(null);

    try {
      const response = await axios.get(`${API_BASE_URL}/weather/${city}`);
      setWeatherData(response.data);
    } catch (err) {
      if (err.response) {
        // Server responded with error status
        setError(err.response.data.detail || 'Failed to fetch weather data');
      } else if (err.request) {
        // Request was made but no response received
        setError('Unable to connect to weather service. Make sure the backend is running.');
      } else {
        // Something else happened
        setError('An unexpected error occurred');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    fetchWeather();
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      fetchWeather();
    }
  };

  return (
    <div className="App">
      <div className="weather-container">
        <h1>🌤️ Weather App</h1>
        
        <div className="search-section">
          <form onSubmit={handleSubmit}>
            <input
              type="text"
              value={city}
              onChange={(e) => setCity(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Enter city name (e.g., London, New York)"
              className="city-input"
              disabled={loading}
            />
            <button 
              type="submit" 
              className="search-button"
              disabled={loading || !city.trim()}
            >
              {loading ? 'Loading...' : 'Get Weather'}
            </button>
          </form>
        </div>

        {error && (
          <div className="error-message">
            <p>❌ {error}</p>
          </div>
        )}

        {weatherData && (
          <div className="weather-display">
            <h2>Weather in {weatherData.city}</h2>
            <div className="weather-grid">
              <div className="weather-item">
                <span className="weather-label">Temperature</span>
                <span className="weather-value">{weatherData.temperature}°C</span>
              </div>
              <div className="weather-item">
                <span className="weather-label">Humidity</span>
                <span className="weather-value">{weatherData.humidity}%</span>
              </div>
              <div className="weather-item">
                <span className="weather-label">Wind Speed</span>
                <span className="weather-value">{weatherData.wind_speed} km/h</span>
              </div>
              <div className="weather-item">
                <span className="weather-label">Condition</span>
                <span className="weather-value">{weatherData.condition}</span>
              </div>
            </div>
          </div>
        )}

        {!weatherData && !error && !loading && (
          <div className="welcome-message">
            <p>👋 Enter a city name to get current weather information!</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;