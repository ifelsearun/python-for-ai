import requests


def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

    response = requests.get(url)
    data = response.json()

    return data["current"]["temperature_2m"]


kerala_temp = get_weather(latitude=10.0, longitude=76.3)
mp_temp = get_weather(latitude=23.5, longitude=78.5)
kashmir_temp = get_weather(latitude=33.09, longitude=74.79)

print(f"The temperature of Kerala is : {kerala_temp}°C")
print(f"The temperature of Madhya Pradhesh is : {mp_temp}°C")
print(f"The temperature of Kashmir is : {kashmir_temp}°C")
