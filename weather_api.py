import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

class WeatherClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("WEATHER_API_KEY")
        if not self.api_key:
            raise Exception("API key not found. Make sure it's provided or in your .env file.")

    def get_weather(self, city):
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric'
        }

        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            raise Exception(f"Error fetching weather data: {data.get('message', 'Unknown error')}")

        return {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'weather': data['weather'][0]['description'],
            'humidity': data['main']['humidity']
        }

# For backward compatibility
def get_weather(city):
    client = WeatherClient()
    return client.get_weather(city)
