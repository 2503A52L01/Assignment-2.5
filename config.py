import os

# Load environment variables from .env file
API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Configuration settings
class Config:
    API_KEY = API_KEY
    BASE_URL = BASE_URL
    DEFAULT_UNITS = 'metric'  # Default units for temperature
    TIMEOUT = 10  # Timeout for API requests in seconds