
from backend.weather_api import get_current_weather

city = "Chennai"

weather = get_current_weather(city)

if "error" in weather:
    print("ERROR:", weather["error"])
else:
    print("WEATHER API CONNECTED SUCCESSFULLY!")
    print("City:", weather["city"])
    print("Country:", weather["country"])
    print("Temperature:", weather["temperature"], "°C")
    print("Feels Like:", weather["feels_like"], "°C")
    print("Humidity:", weather["humidity"], "%")
    print("Pressure:", weather["pressure"], "hPa")
    print("Description:", weather["description"])
    print("Wind Speed:", weather["wind_speed"], "m/s")
