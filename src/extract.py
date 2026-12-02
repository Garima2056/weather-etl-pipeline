import requests

API_URL = "https://api.open-meteo.com/v1/forecast"


def extract_weather(latitude, longitude):
    """Fetch daily weather forecast from Open-Meteo and return the raw JSON."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Asia/Kolkata",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()