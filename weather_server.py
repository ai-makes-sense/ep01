"""A tiny but REAL MCP server: live weather for any city — no API key needed.

Powered by Open-Meteo (free, keyless). Works on Windows, macOS, and Linux.
The point of the video, made real: connect this to Claude and it can suddenly
answer "what's the weather in Tokyo?" with live data — your AI reaching the
real world through one small server.

Run standalone:  uv run python weather_server.py
Or connect it to Claude Desktop / Claude Code (see README.md).
"""
import json
import urllib.parse
import urllib.request

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# Open-Meteo "weather codes" -> plain English (a friendly subset).
CODES = {0: "clear sky", 1: "mainly clear", 2: "partly cloudy", 3: "overcast",
         45: "fog", 48: "freezing fog", 51: "light drizzle", 53: "drizzle",
         61: "light rain", 63: "rain", 65: "heavy rain", 71: "light snow",
         73: "snow", 75: "heavy snow", 80: "rain showers", 81: "rain showers",
         82: "violent rain showers", 95: "thunderstorm", 96: "thunderstorm with hail"}


def _get(url: str, params: dict) -> dict:
    """Tiny stdlib HTTP GET — keeps this dependency-free and cross-platform."""
    with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=15) as r:
        return json.load(r)


@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current weather for a city anywhere in the world.

    Example: get_weather("Tokyo") -> "Tokyo, Japan: 18.4°C, partly cloudy, wind 9 km/h".
    """
    places = _get(GEO_URL, {"name": city, "count": 1}).get("results")
    if not places:
        return f"Couldn't find a place called '{city}'. Try a city name like 'Paris'."
    place = places[0]
    cur = _get(FORECAST_URL, {
        "latitude": place["latitude"], "longitude": place["longitude"],
        "current": "temperature_2m,weather_code,wind_speed_10m",
    })["current"]
    where = f"{place['name']}, {place.get('country', '')}".strip(", ")
    desc = CODES.get(cur["weather_code"], "unknown conditions")
    return f"{where}: {cur['temperature_2m']}°C, {desc}, wind {cur['wind_speed_10m']} km/h."


if __name__ == "__main__":
    mcp.run()  # stdio transport — the client launches this file and talks over stdin/stdout
