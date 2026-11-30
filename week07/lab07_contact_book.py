"""JSON persistence helpers for a contact list."""

import json


def save_contacts_to_json(contacts, filename):
    """Write contacts to a JSON file with readable indentation."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


def load_contacts_from_json(filename):
    """Load contacts from a JSON file, returning [] if it is absent."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
