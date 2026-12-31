def check_weather_alerts(temperature, humidity, wind_speed):

    alerts = []

    if temperature >= 40:
        alerts.append("Extreme Heat Alert!")

    if humidity >= 85:
        alerts.append("High Humidity Alert!")

    if wind_speed >= 50:
        alerts.append("Strong Wind Alert!")

    if not alerts:
        alerts.append("No Weather Alerts")

    return alerts


def get_alert_level(temperature, wind_speed):

    if temperature >= 40 or wind_speed >= 50:
        return "High"

    elif temperature >= 35 or wind_speed >= 30:
        return "Medium"

    else:
        return "Low"