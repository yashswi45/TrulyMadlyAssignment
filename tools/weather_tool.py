import os
import requests
from typing import Dict
from dotenv import load_dotenv

load_dotenv()


def get_weather(city: str) -> Dict:
    """
    Fetches current weather for a specific city using OpenWeatherMap.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return {"error": "Missing OPENWEATHER_API_KEY in environment variables."}

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return {
            "city": data.get("name"),
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "error": None
        }
    else:
        return {"error": f"Failed to fetch weather: {response.status_code}", "details": response.text}