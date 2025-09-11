Full-Stack Weather Application
A modern full-stack weather application built with FastAPI (Python) backend and React (JavaScript) frontend, containerized with Docker.

Features

Real-time weather data from WeatherAPI.com
React frontend with responsive design
FastAPI backend with automatic API documentation
Comprehensive error handling for better user experience
Unit tests for backend
Docker containerization for consistent deployment
Docker Compose orchestration for multi-service management

🏗Architecture
┌─────────────────┐    HTTP         ┌─────────────────┐    HTTP         ┌─────────────────┐
│   React App     │◄──────────────► │   FastAPI       │◄──────────────► │  WeatherAPI.com │
│   (Frontend)    │                 │   (Backend)     │                 │  (External API) │
│   Port: 3000    │                 │   Port: 8000    │                 │                 │
└─────────────────┘                 └─────────────────┘                 └─────────────────┘
📋 Prerequisites

Node.js (v16 or higher)
Python (v3.9 or higher)
Docker & Docker Compose
WeatherAPI Key - Get free key on weatherapi.com

Quick Start (Docker - Recommended)
1. Clone and Setup
bashgit clone <https://github.com/Adebayo001/weather-app.git>
cd weather-app
2. Configure Environment
bash# Create environment file
cp .env.example .env

Edit .env and add your WeatherAPI key
WEATHER_API_KEY=9100c5f5e60240fdb0500406250909
3. Run with Docker
bash# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up --build -d
4. Access Application

Frontend: http://localhost:3000
Backend API: http://localhost:8000
API Documentation: http://localhost:8000/docs

5. Stop Services
bashdocker-compose down
🛠️ Manual Setup (Development)
Backend Setup
bash# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
echo "WEATHER_API_KEY=9100c5f5e60240fdb0500406250909" > .env
echo "WEATHER_API_BASE_URL=http://api.weatherapi.com/v1" >> .env

# Run backend server
python main.py
Backend will be available at: http://localhost:8000
Frontend Setup
bash# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm start
Frontend will be available at: http://localhost:3000
🧪 Running Tests
Backend Tests
bashcd backend
source venv/bin/activate
pytest -v

# With coverage
pytest --cov=main --cov-report=html
Frontend Tests
bashcd frontend
npm test

# Or run once
npm test -- --watchAll=false

📁 Project Structure
weather-app/
├── backend/                  # FastAPI backend
│   ├── tests/               # Backend unit tests
│   │   ├── __init__.py
│   │   └── test_main.py
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   ├── .env                 # Environment variables
│   ├── Dockerfile          # Backend container config
│   └── pytest.ini         # Test configuration
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Application styles
│   │   └── index.js        # React entry point
│   ├── package.json        # Node.js dependencies
│   └── Dockerfile         # Frontend container config
├── docker-compose.yml     # Multi-service orchestration
├── .env                   # Environment variables for Docker
├── .gitignore            # Git ignore rules
├── .readme.md            # this file



🔧 Configuration
Environment Variables
Create .env file in the root directory:
envWEATHER_API_KEY=your_weatherapi_key_here
Create backend/.env file for manual setup:
envWEATHER_API_KEY=your_weatherapi_key_here
WEATHER_API_BASE_URL=http://api.weatherapi.com/v1
Getting WeatherAPI Key

Visit WeatherAPI.com
Sign up for a free account
Copy your API key from the dashboard
Add it to your .env files

📡 API Endpoints
Backend API (http://localhost:8000)
MethodEndpointDescriptionGET/Health checkGET/weather/{city}Get weather data for cityGET/docsInteractive API documentation
Example API Response
json{
  "city": "London",
  "temperature": 15.0,
  "humidity": 78,
  "wind_speed": 12.5,
  "condition": "Partly cloudy"
}

Docker Information
Images Built

weather-app-backend: FastAPI application
weather-app-frontend: React application

Services

backend: FastAPI server on port 8000
frontend: React development server on port 3000

Docker Commands
bash# Build only
docker-compose build

# Run in background
docker-compose up -d

# View logs
docker-compose logs

# Stop services
docker-compose down

# Remove containers and volumes
docker-compose down -v
🚦 Testing Strategy
Backend Tests

Unit tests with pytest
Mocking external API calls
Error handling validation
Endpoint functionality testing


🔍 Troubleshooting
Common Issues
"Command not found: python"

Try python3 instead of python
Ensure Python is installed and in PATH

"Command not found: npx"

Install Node.js which includes npx
Restart terminal after installation

"Cannot connect to Docker daemon"

Start Docker Desktop
Ensure Docker daemon is running

"API key error"

Verify your WeatherAPI key is correct
Check .env file exists and is properly formatted


"Port already in use"

Kill existing processes on ports 3000/8000
Or change ports in configuration

Debug Commands
bash# Check if services are running
curl http://localhost:8000/
curl http://localhost:3000/

# View Docker containers
docker ps

# Check Docker logs
docker-compose logs backend
docker-compose logs frontend
🎯 Development Workflow

Start backend: cd backend && python main.py
Start frontend: cd frontend && npm start
Run tests: pytest (backend) and npm test (frontend)
Build containers: docker-compose build
Deploy: docker-compose up

📈 Production Considerations
For production deployment, consider:

Use environment-specific Docker Compose files
Set up reverse proxy (nginx)
Enable HTTPS/SSL certificates
Use production database for caching
Implement logging and monitoring
Use production React build (npm run build)
Configure rate limiting and security headers

Contributing

Fork the repository
Create feature branch: git checkout -b feature-name
Make changes and test thoroughly
Commit changes: git commit -am 'Add feature'
Push to branch: git push origin feature-name
Submit pull request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

Author
S.O. ADEBAYO

GitHub: @Adebayo001
Email: adexcom01@gmail.com


Assessment Completion
This project demonstrates:

✅ Full-stack development (React + FastAPI)
✅ API integration (WeatherAPI.com)
✅ Database/External service integration
✅ Unit testing (pytest)
✅ Error handling and validation
✅ Docker containerization
✅ Docker Compose orchestration
✅ Modern development practices
✅ Clean, maintainable code
✅ Comprehensive documentation

Built as a technical assessment for a full-stack developer internship position.
