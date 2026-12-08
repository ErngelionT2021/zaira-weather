import os
import requests
import psycopg
from dotenv import load_dotenv

load_dotenv()

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -8.761,
    "longitude": 157.967,
    "daily": "precipitation_sum,precipitation_probability_max",
    "timezone": "Pacific/Guadalcanal",
    "forecast_days": 2,
}
data = requests.get(url, params=params).json()["daily"]

print("Tomorrow:", data["time"][1])
print("Rain (mm):", data["precipitation_sum"][1])
print("Chance of Rain (%):", data["precipitation_probability_max"][1])

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    conn.execute("""
        INSERT INTO forecasts (forecast_date, rain_mm, rain_chance)
        VALUES (%s, %s, %s)
        ON CONFLICT (forecast_date)
        DO UPDATE SET rain_mm = EXCLUDED.rain_mm,
                      rain_chance = EXCLUDED.rain_chance
    """, (data["time"][1], data["precipitation_sum"][1], data["precipitation_probability_max"][1]))

print("Saved!")