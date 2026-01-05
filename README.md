# Weather App API Practice

A Python application that connects to the WeatherAPI to fetch and display weather data for multiple cities using Pandas DataFrames.

## Features

- ✅ Connect to WeatherAPI with personal API key
- ✅ Work with JSON data returned from the API
- ✅ Reusable Python function to fetch weather data
- ✅ Display weather data for multiple cities using Pandas DataFrames

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python weather_app.py
   ```

## API Key

The API key is stored in `weather_app.py`. Make sure to keep it secure and never commit it to public repositories in production.

## Usage

The script includes:
- `fetch_weather_data()`: A reusable function to fetch weather data for a single city
- `get_weather_for_multiple_cities()`: Fetches weather data for multiple cities and returns a Pandas DataFrame

## Example Output

The script will:
1. Make a test API request to verify connectivity
2. Fetch weather data for multiple cities (New York, London, Tokyo, Paris, Sydney, Dubai)
3. Display the data in a formatted Pandas DataFrame
4. Show weather statistics (average, highest, lowest temperatures, etc.)

## API Documentation

For more information about the WeatherAPI, visit: https://www.weatherapi.com/docs/

