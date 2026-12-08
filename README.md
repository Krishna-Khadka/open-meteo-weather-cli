# Open-Meteo Weather CLI

A lightweight Python command-line script that fetches current weather data for any city using the **Open-Meteo** Geocoding and Forecast APIs—no API key required.

## Features

- Looks up latitude and longitude by city name via Open-Meteo Geocoding
- Displays current temperature (°C), relative humidity (%), and wind speed (km/h)
- Handles network timeouts, HTTP errors, empty inputs, and missing locations gracefully

## Prerequisites

- Python 3.10+
- `requests` library

## Setup

Clone the repository and install dependencies:

```bash
git clone [https://github.com/your-username/open-meteo-weather-cli.git](https://github.com/your-username/open-meteo-weather-cli.git)
cd open-meteo-weather-cli
pip install requests
```

If you use `uv`:

```bash
uv add requests
```

## Usage

Run the script and enter a city name when prompted:

```bash
python main.py
```

Example interaction:

```text
Enter city name: Itahari

WEATHER REPORT
Location: Itahari, Koshi Province, Nepal
Temperature: 24.5 °C
Humidity: 62 %
Wind Speed: 8.3 km/h
```

## API Attribution

Weather and geocoding data are provided by [Open-Meteo](https://open-meteo.com/) under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.