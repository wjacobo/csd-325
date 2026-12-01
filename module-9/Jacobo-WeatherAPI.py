
# Name: Walter Jacobo
# Date: November 2026
# Assignment: CSD325 Module 9.2 - APIs
# Purpose: Retrieve and format weather information using an API.

import requests


def main():
    """Retrieve current weather information for San Antonio."""

    # Open-Meteo weather API.
    url = "https://api.open-meteo.com/v1/forecast"

    # Request current conditions in Fahrenheit and mph.
    parameters = {
        "latitude": 29.4241,
        "longitude": -98.4936,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "timezone": "America/Chicago"
    }

    try:
        response = requests.get(url, params=parameters, timeout=15)

        # Test the API connection.
        print("San Antonio Weather API")
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            print("Connection successful.")

            # Print the unformatted JSON response.
            print("\nOriginal API Response:")
            print(response.text)

            # Convert JSON data into Python data.
            weather_data = response.json()
            current = weather_data["current"]

            # Print formatted weather information.
            print("\nFormatted Weather Information:")
            print("Location: San Antonio, Texas")
            print(f"Time: {current['time']}")
            print(f"Temperature: {current['temperature_2m']} F")
            print(f"Humidity: {current['relative_humidity_2m']}%")
            print(f"Wind Speed: {current['wind_speed_10m']} mph")

        else:
            print("Unable to retrieve weather information.")

    except requests.RequestException as error:
        print(f"Connection error: {error}")


if __name__ == "__main__":
    main()
