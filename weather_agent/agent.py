import json
import urllib.parse
import urllib.request

# WMO Weather interpretation codes used by Open-Meteo
WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
}

WEATHER_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": (
                "Fetch live current weather data (temperature, humidity, wind speed, "
                "and conditions) for any city when real-time weather information is needed."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. 'Kolkata', 'Munger', 'London', or 'Tokyo'",
                    },
                    "country_code": {
                        "type": "string",
                        "description": "Optional 2-letter ISO country code, e.g. 'IN', 'US', 'GB'",
                    },
                },
                "required": ["city"],
            },
        },
    }
]


def _fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "weather-agent/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_current_weather(city: str, country_code: str = "") -> str:
    """Resolve city coordinates and fetch live weather via Open-Meteo (no API key needed)."""
    try:
        # 1. Geocode city name -> latitude & longitude
        geo_params = {"name": city, "count": 5, "language": "en", "format": "json"}
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?{urllib.parse.urlencode(geo_params)}"
        geo_data = _fetch_json(geo_url)

        results = geo_data.get("results") or []
        if not results:
            return json.dumps({"error": f"City '{city}' not found."})

        # Filter by country_code if provided
        location = results[0]
        if country_code:
            cc = country_code.strip().upper()
            for r in results:
                if r.get("country_code", "").upper() == cc:
                    location = r
                    break

        lat = location["latitude"]
        lon = location["longitude"]
        resolved_name = f"{location.get('name')}, {location.get('admin1', '')}, {location.get('country', '')}".replace(", ,", ",")

        # 2. Fetch live current weather
        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
            "timezone": "auto",
        }
        weather_url = f"https://api.open-meteo.com/v1/forecast?{urllib.parse.urlencode(weather_params)}"
        weather_data = _fetch_json(weather_url)
        current = weather_data.get("current", {})

        code = current.get("weather_code", -1)
        payload = {
            "location": resolved_name,
            "observation_time": current.get("time"),
            "condition": WMO_CODES.get(code, f"Weather code {code}"),
            "temperature_celsius": current.get("temperature_2m"),
            "feels_like_celsius": current.get("apparent_temperature"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
        }
        return json.dumps(payload)

    except Exception as e:
        return json.dumps({"error": f"Failed to fetch weather: {str(e)}"})


AVAILABLE_FUNCTIONS = {
    "get_current_weather": get_current_weather,
}