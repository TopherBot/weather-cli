# weather-cli

A tiny, zero‑dependency Python CLI that shows the current temperature for any city.

## Features
- No external libraries required (uses only the Python standard library)
- Works on Windows, macOS, and Linux
- Fast, single‑file implementation

## Prerequisites
- Python 3.8 or newer installed on your system.

## Usage
```bash
python weather_cli.py "New York"
```
The script will resolve the city name to latitude/longitude via the Open‑Meteo **Geocoding API**, then fetch the current temperature from the **Weather API** and display it.

## Example Output
```
City: New York, NY, US
Latitude: 40.71, Longitude: -74.01
Current temperature: 22.3 °C
```

## License
This project is released under the MIT License – see the LICENSE file in the repository.
