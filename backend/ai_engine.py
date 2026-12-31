
def get_weather_recommendation(temperature, humidity, wind_speed):

    recommendations = []

    # Temperature analysis
    if temperature >= 35:
        recommendations.append(
            "Extreme heat! Stay hydrated and avoid direct sunlight."
        )

    elif temperature >= 30:
        recommendations.append(
            "Warm weather. Drink plenty of water."
        )

    elif temperature >= 20:
        recommendations.append(
            "Pleasant temperature. Enjoy your day!"
        )

    elif temperature >= 10:
        recommendations.append(
            "Cool weather. Wear comfortable warm clothes."
        )

    else:
        recommendations.append(
            "Very cold weather. Wear warm clothes."
        )

    # Humidity analysis
    if humidity >= 80:
        recommendations.append(
            "High humidity. Stay cool and avoid excessive physical activity."
        )

    elif humidity <= 30:
        recommendations.append(
            "Low humidity. Drink water and maintain skin hydration."
        )

    # Wind analysis
    if wind_speed >= 40:
        recommendations.append(
            "Strong winds detected. Be careful outdoors."
        )

    elif wind_speed >= 20:
        recommendations.append(
            "Moderate winds. Secure lightweight outdoor objects."
        )

    else:
        recommendations.append(
            "Wind conditions are relatively calm."
        )

    return " ".join(recommendations)


def analyze_weather(temperature, humidity, wind_speed):

    recommendation = get_weather_recommendation(
        temperature,
        humidity,
        wind_speed
    )

    result = {
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "recommendation": recommendation
    }

    return result
