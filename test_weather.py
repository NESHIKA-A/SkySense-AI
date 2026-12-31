from backend.weather_api import get_current_weather

weather = get_current_weather("Chennai")

if "error" in weather:
    print("ERROR:", weather["error"])
else:
    print("WEATHER API CONNECTED SUCCESSFULLY!")
    print(weather)