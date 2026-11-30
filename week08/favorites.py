"""Persistent location favorites."""

import json


class FavoritesManager:
    """Manage named locations in a JSON file."""

    def __init__(self, filename):
        self.filename = filename
        try:
            with open(filename, encoding="utf-8") as file:
                stored = json.load(file)
            self._favorites = {str(name).casefold(): {"name": name, "location": value["location"]}
                               for name, value in stored.items()}
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            self._favorites = {}

    def _save(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self._favorites, file, indent=4)

    def add(self, name, location):
        """Add a favorite; return False when its name already exists."""
        key = name.casefold()
        if key in self._favorites:
            return False
        self._favorites[key] = {"name": name, "location": location}
        self._save()
        return True

    def remove(self, name):
        """Remove a favorite by name, returning whether it existed."""
        if name.casefold() not in self._favorites:
            return False
        del self._favorites[name.casefold()]
        self._save()
        return True

    def list_all(self):
        """Return a mapping of favorite names to locations."""
        return {item["name"]: item["location"] for item in self._favorites.values()}

    def get_location(self, name):
        """Return a saved location, or None if the name is unknown."""
        item = self._favorites.get(name.casefold())
        return item["location"] if item else None
