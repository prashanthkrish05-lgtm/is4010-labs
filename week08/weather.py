"""Command-line interface for the weather application."""

import argparse
import json
import os
import sys
from pathlib import Path

from week08.favorites import FavoritesManager
from week08.weather_api import WeatherAPI, format_current_weather, format_forecast

FAVORITES_FILE = Path(__file__).with_name("favorites.json")


def load_api_key():
    """Read the API key from the environment or local ignored config."""
    key = os.environ.get("WEATHER_API_KEY")
    if key:
        return key
    try:
        from week08.config import API_KEY
        return API_KEY
    except (ImportError, AttributeError):
        return None


def build_parser():
    """Create the command parser."""
    parser = argparse.ArgumentParser(description="Get weather and manage favorite locations")
    commands = parser.add_subparsers(dest="command", required=True)
    current = commands.add_parser("current")
    current.add_argument("location")
    forecast = commands.add_parser("forecast")
    forecast.add_argument("location")
    forecast.add_argument("--days", type=int, default=3)
    favorites = commands.add_parser("favorites")
    sub = favorites.add_subparsers(dest="favorites_command", required=True)
    add = sub.add_parser("add")
    add.add_argument("name")
    add.add_argument("location")
    sub.add_parser("list")
    remove = sub.add_parser("remove")
    remove.add_argument("name")
    return parser


def main(argv=None) -> int:
    """Run one weather or favorites command; return its process status."""
    args = build_parser().parse_args(argv)
    favorites = FavoritesManager(FAVORITES_FILE)
    if args.command == "favorites":
        if args.favorites_command == "add":
            if not favorites.add(args.name, args.location):
                print(f"Favorite already exists: {args.name}", file=sys.stderr)
                return 1
            print(f"Added {args.name}")
            return 0
        if args.favorites_command == "remove":
            if not favorites.remove(args.name):
                print(f"Favorite not found: {args.name}", file=sys.stderr)
                return 1
            print(f"Removed {args.name}")
            return 0
        for name, location in favorites.list_all().items():
            print(f"{name}: {location}")
        return 0

    key = load_api_key()
    if not key:
        print("Missing weather API key", file=sys.stderr)
        return 1
    location = favorites.get_location(args.location) or args.location
    client = WeatherAPI(key)
    try:
        data = (client.get_current_weather(location) if args.command == "current"
                else client.get_forecast(location, args.days))
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    if data is None:
        print("Weather request failed", file=sys.stderr)
        return 1
    print(format_current_weather(data) if args.command == "current" else format_forecast(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
