"""Weather API client and response formatters."""

import requests


class WeatherAPI:
    """Small client for current conditions and forecasts."""

    def __init__(self, api_key, base_url="https://api.weatherapi.com/v1"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    def _get(self, endpoint, location, **params):
        try:
            response = requests.get(f"{self.base_url}/{endpoint}.json",
                                    params={"key": self.api_key, "q": location, **params}, timeout=10)
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.RequestException, ValueError):
            return None

    def get_current_weather(self, location):
        return self._get("current", location)

    def get_forecast(self, location, days=3):
        if not 1 <= days <= 3:
            raise ValueError("days must be between 1 and 3")
        return self._get("forecast", location, days=days)


def format_current_weather(data):
    """Format a current-weather API response."""
    location, current = data["location"], data["current"]
    return (f"{location['name']}, {location['country']}: "
            f"{current['temp_f']}°F, {current['condition']['text']}")


def format_forecast(data):
    """Format each forecast day on its own line."""
    days = data["forecast"]["forecastday"]
    return "\n".join(
        f"{day['date']}: high {day['day']['maxtemp_f']}°F, "
        f"low {day['day']['mintemp_f']}°F, {day['day']['condition']['text']}"
        for day in days
    )
