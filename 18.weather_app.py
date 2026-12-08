import requests

try:
    city = input("Enter city name: ")

    # Find city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1, #Number of matching locations requested.
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=10
    )

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        print("City not found. Please try another city.")

    else:
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "Unknown")

        # Get Weather Information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        weather_response.raise_for_status()

        weather_data = weather_response.json()

        # Extract Weather values

        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]

        # Display weather report
        print("\n WEATHER REPORT ")
        print("City:", city_name)
        print("Country:", country)
        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("Wind Speed:", wind_speed, "km/h")

except requests.exceptions.Timeout:
    print("The API request timed out.")

except requests.exceptions.RequestException as error:
    print("API request error:", error)

except (KeyError, IndexError, TypeError) as error:
    print("Unexpected API response:", error)

