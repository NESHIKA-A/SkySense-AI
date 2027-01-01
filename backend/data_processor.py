import pandas as pd


def process_weather_data(data):

    df = pd.DataFrame(data)

    if df.empty:
        return df

    df = df.dropna()

    return df


def calculate_average_temperature(data):

    if not data:
        return 0

    valid_data = [
        value for value in data
        if value is not None
    ]

    if not valid_data:
        return 0

    average = sum(valid_data) / len(valid_data)

    return round(average, 2)


def get_temperature_status(temperature):

    if temperature >= 35:
        return "Hot"

    elif temperature >= 25:
        return "Warm"

    elif temperature >= 15:
        return "Moderate"

    else:
        return "Cold"