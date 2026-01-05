import requests
import pandas as pd

API_KEY = "29a0362f3300443489331642260501"

def fetch_weather_data(city):
    """Fetch weather data for a city"""
    url = "http://api.weatherapi.com/v1/current.json"
    params = {"key": API_KEY, "q": city}
    response = requests.get(url, params=params)
    return response.json() if response.status_code == 200 else None

# Fetch weather for multiple cities
cities = ["New York", "London", "Tokyo", "Paris", "Sydney", "Dubai"]
weather_data = []

for city in cities:
    data = fetch_weather_data(city)
    if data:
        weather_data.append({
            "City": data['location']['name'],
            "Country": data['location']['country'],
            "Temperature (C)": data['current']['temp_c'],
            "Condition": data['current']['condition']['text'],
            "Humidity (%)": data['current']['humidity'],
            "Wind Speed (kph)": data['current']['wind_kph']
        })

# Display as DataFrame
df = pd.DataFrame(weather_data)
print(df)
