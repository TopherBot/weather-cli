#!/usr/bin/env python3
"""weather_cli.py – A tiny CLI to show current temperature for a city.

This script performs two HTTP requests using the standard library:
1. Geocoding API (Open‑Meteo) to convert a city name to latitude & longitude.
2. Weather API (Open‑Meteo) to fetch the current temperature.

Usage:
    python weather_cli.py "City Name"
"""

import sys
import json
import urllib.request
import urllib.parse

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_json(url: str) -> dict:
    """Retrieve JSON data from *url* and return it as a Python dict.
    Raises a RuntimeError on HTTP or JSON errors.
    """
    try:
        with urllib.request.urlopen(url) as response:
            if response.status != 200:
                raise RuntimeError(f"HTTP {response.status} error for {url}")
            data = response.read().decode("utf-8")
            return json.loads(data)
    except Exception as exc:
        raise RuntimeError(f"Failed to fetch {url}: {exc}") from exc


def get_coordinates(city: str) -> tuple:
    """Return (latitude, longitude, display_name) for *city*.
    Raises RuntimeError if the city cannot be resolved.
    """
    query = urllib.parse.urlencode({"name": city, "count": 1, "language": "en", "format": "json"})
    url = f"{GEOCODE_URL}?{query}"
    data = fetch_json(url)
    results = data.get("results")
    if not results:
        raise RuntimeError(f"No location found for '{city}'.")
    loc = results[0]
    return loc["latitude"], loc["longitude"], loc["name"] + ", " + loc.get("country", "")


def get_current_temperature(lat: float, lon: float) -> float:
    """Return the current temperature in Celsius for the given coordinates.
    """
    query = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "temperature_unit": "celsius"
    })
    url = f"{WEATHER_URL}?{query}"
    data = fetch_json(url)
    cw = data.get("current_weather")
    if not cw:
        raise RuntimeError("Weather API did not return current weather data.")
    return cw["temperature"]


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python weather_cli.py \"City Name\"")
        sys.exit(1)
    city_input = " ".join(sys.argv[1:])
    try:
        lat, lon, display_name = get_coordinates(city_input)
        temp_c = get_current_temperature(lat, lon)
        print(f"City: {display_name}")
        print(f"Latitude: {lat:.2f}, Longitude: {lon:.2f}")
        print(f"Current temperature: {temp_c:.1f}\u00B0C")
    except RuntimeError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
