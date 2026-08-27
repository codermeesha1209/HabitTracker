import json
import os

from habit import Habit


class Storage:
    """Handles saving and loading habits using a JSON file."""

    def __init__(self, filename="data/habits.json"):
        """Initialize storage with the location of the JSON file."""
        self.filename = filename

    def save(self, habits):
        """Save a list of habits to the JSON file."""
        directory = os.path.dirname(self.filename)

        if directory:
            os.makedirs(directory, exist_ok=True)

        data = [habit.to_dict() for habit in habits]

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self):
        """Load habits from the JSON file."""
        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        return [Habit.from_dict(item) for item in data]