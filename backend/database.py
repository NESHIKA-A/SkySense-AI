import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DATABASE_NAME = DATA_DIR / "skysense.db"

def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature REAL,
            humidity REAL,
            wind_speed REAL,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_weather(city, temperature, humidity, wind_speed):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO weather_history
        (city, temperature, humidity, wind_speed)
        VALUES (?, ?, ?, ?)
    """, (city, temperature, humidity, wind_speed))

    connection.commit()
    connection.close()


def get_weather_history():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM weather_history")

    data = cursor.fetchall()
    connection.close()

    return data