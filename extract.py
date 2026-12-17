import requests


def extract(city, start_date, end_date):

    # Geocoding API: Convert city name into coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    # Send HTTP request to the Geocoding API
    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=30
    )

    # Raise an exception if the HTTP request fails
    geo_response.raise_for_status()

    # Convert JSON response into a Python dictionary
    geo_data = geo_response.json()

    # Validate that the requested city exists
    if not geo_data.get("results"):
        raise ValueError(f"City not found: {city}")

    # Retrieve the first matching location
    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Historical Weather API
    weather_url = "https://archive-api.open-meteo.com/v1/archive"

    # Define the requested weather variables
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "temperature_2m_mean",
            "precipitation_sum",
            "wind_speed_10m_max"
        ],
        "timezone": "auto"
    }

    # Request historical weather data
    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=30
    )

    weather_response.raise_for_status()

    # Parse the JSON response
    weather_data = weather_response.json()

    # Validate that daily weather data is available
    if not weather_data.get("daily"):
        raise ValueError("No weather data returned")

    # Return location information and raw weather data
    return location, weather_data["daily"]