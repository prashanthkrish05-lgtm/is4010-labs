"""Minimal JSON API client."""

import requests


def get_api_data(url):
    """Fetch and decode JSON, returning None for request/JSON failures."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.exceptions.RequestException, ValueError):
        return None
