import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "SkySense AI"
APP_VERSION = "1.0.0"

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

DEFAULT_CITY = "Chennai"

SUPPORTED_LANGUAGES = [
    "English",
    "Tamil",
    "Hindi",
    "Telugu",
    "Malayalam"
]

THEME_COLOR = "#B9A7E8"
BACKGROUND_COLOR = "#F8F5FF"