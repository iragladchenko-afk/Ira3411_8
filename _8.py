import requests
import sqlite3
from datetime import datetime
import time
def get_coordinates(city_name):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
    response = requests.get(url).json()

    if "results" not in response:
        raise Exception("City not found")

    result = response["results"][0]
    lat = result["latitude"]
    lon = result["longitude"]

    return lat, lon

def get_temperature(lat, lon):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&current_weather=true"
    )
    response = requests.get(url).json()
    return response["current_weather"]["temperature"]

def insert_temperature(temperature):
    conn = sqlite3.connect("Homework.sl3")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO weather (date,temp) VALUES (?, ?)", (datetime.now().isoformat(),temperature))

    conn.commit()
    conn.close()
def run_weather_monitor(city):
    lat, lon = get_coordinates(city)

    print(f"Start monitoring weather in {city}...")
    print(f"Coordinates: lat={lat}, lon={lon}\n")

    while True:
        try:
            temp = get_temperature(lat, lon)
            insert_temperature(temp)

            print(f"[{datetime.now()}] {city}: {temp}°C — saved to DB")

        except Exception as e:
            print("Error:", e)

        time.sleep(1800)
if __name__ == "__main__":
    run_weather_monitor("Cherkasy")