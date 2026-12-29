# Date and time
import datetime

today = datetime.date.today()
print(today)  # 2024-01-15

# Operating system
import os

current_dir = os.getcwd()
print(current_dir)

# JSON data
import json

data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)


# Import entire module
import math

result = math.sqrt(16)

# Import specific functions
from math import sqrt, pi

result = sqrt(16)
circle_area = pi * 24**2

# Import with alias
import pandas as pd

df = pd.DataFrame(data)

# Import everything (avoid this!)
from math import *


import pandas as pd

# Create a simple DataFrame
data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "city": ["NYC", "LA", "Chicago"],
}
df = pd.DataFrame(data)
print(df)


import requests

# We need coordinates to get weather data
latitude = 48.85  # Paris latitude
longitude = 2.35  # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

temperature = data["current"]["temperature_2m"]

print(f"Temperature in paris : {temperature} °C")


import requests


def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    return data["current"]["temperature_2m"]


region = input("Enter the region: ")
latitude = float(input("Latitude: "))
longitude = float(input("Longitude: "))

temperature = get_weather(latitude, longitude)

print(f"The temperature of {region} : {temperature} °C")


# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)


import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt


def get_weather_forecast(latitude, longitude):
    today = datetime.now()
    week_ago = today - timedelta(days=7)

    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(url)
    return response.json()


region = input("Enter the region: ")
latitude = float(input("Latitude: "))
longitude = float(input("Longitude: "))

data = get_weather_forecast(latitude, longitude)

daily_data = data["daily"]

df = pd.DataFrame(
    {
        "date": daily_data["time"],
        "max_temp": daily_data["temperature_2m_max"],
        "min_temp": daily_data["temperature_2m_min"],
    }
)

df["date"] = pd.to_datetime(df["date"])


# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df["date"], df["max_temp"], marker="o", label="Max Temp")
plt.plot(df["date"], df["min_temp"], marker="o", label="Min Temp")

# Add labels and title
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.title(f"{region} Weather - Past 7 Days")
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
