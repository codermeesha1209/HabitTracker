from habit import Habit


class HabitTracker:
    """Manages the collection of habits in the application."""

    def __init__(self, habits=None):
        """Initialize the tracker with an optional list of habits."""
        self.habits = habits or []

    def create_habit(self, name, description, periodicity):
        """Create and add a new habit."""
        habit = Habit(name, description, periodicity)
        self.habits.append(habit)
        return habit

    def delete_habit(self, name):
        """Delete a habit by name."""
        for habit in self.habits:
            if habit.name.lower() == name.lower():
                self.habits.remove(habit)
                return True

        return False

    def get_habit(self, name):
        """Find a habit by name."""
        for habit in self.habits:
            if habit.name.lower() == name.lower():
                return habit

        return None

    def complete_habit(self, name):
        """Mark a habit as completed."""
        habit = self.get_habit(name)

        if habit is None:
            return False

        habit.complete()
        return True

    def get_all_habits(self):
        """Return all currently tracked habits."""
        return self.habits