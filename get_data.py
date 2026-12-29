import os
from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import pandas as pd
import requests

# 1. Get 7 days of weather

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Palakkad weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=10.7744&longitude=76.6563&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()

# -------------------------------------

# 2. Load into pandas

# Extract the daily data
daily_data = data["daily"]

# Create a DataFrame
df = pd.DataFrame(
    {
        "date": daily_data["time"],
        "max_temp": daily_data["temperature_2m_max"],
        "min_temp": daily_data["temperature_2m_min"],
    }
)

# Convert date strings to datetime
df["date"] = pd.to_datetime(df["date"])


# -------------------------------------

# 3. Visualize the data

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df["date"], df["max_temp"], marker="o", label="max_temp")
plt.plot(df["date"], df["min_temp"], marker="o", label="min_temp")

# Add labels and title
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.title("Palakkad Weather - Past 7 Days")
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig("weather_chart.png")
plt.show()


# ---------------------------------------

# 4. Save to CSV (for future use)

# Create data folder if it doesn't exist
if not os.path.exists("data"):
    os.makedirs("data")


# Save to CSV
df.to_csv("data/palakkad_weather.csv", index=False)
print("Data saved to data/palakkad_weather.csv")
