
import streamlit as st
import requests
import os
from dotenv import load_dotenv
from backend.database import save_weather

# Load local .env file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, "frontend", ".env")

load_dotenv(ENV_PATH)

# Get API key from local environment or Streamlit Cloud Secrets
API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets.get("OPENWEATHER_API_KEY")
    except Exception:
        API_KEY = None

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_current_weather(city):

    if not API_KEY:
        return {
            "error": "OpenWeather API key not found. Check Streamlit Secrets."
        }

    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        weather_info = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "description": data["weather"][0]["description"],
            "icon": data["weather"][0]["icon"],
            "wind_speed": data["wind"]["speed"]
        }
                # Save live weather data into database
        try:
            save_weather(
                weather_info["city"],
                weather_info["temperature"],
                weather_info["humidity"],
                weather_info["wind_speed"]
            )
        except Exception as e:
            print("Database save error:", e)

        return weather_info

    except requests.exceptions.HTTPError:
        try:
            error_message = response.json().get(
                "message", "Unknown API error"
            )
        except ValueError:
            error_message = "Unknown API error"

        return {
            "error": f"OpenWeather API Error ({response.status_code}): {error_message}"
        }

    except requests.exceptions.Timeout:
        return {
            "error": "Weather service timed out. Please try again."
        }

    except requests.exceptions.RequestException as e:
        return {
            "error": f"Connection Error: {str(e)}"
        }

    except (KeyError, ValueError):
        return {
            "error": "Unexpected weather data received."
        }
