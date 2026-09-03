from datetime import datetime, timedelta


class Habit:
    """Represents a habit that can be completed on a daily or weekly basis."""

    VALID_PERIODICITIES = ("daily", "weekly")

    def __init__(
            self,
            name,
            description,
            periodicity,
            created_at=None,
            completions=None
    ):
        """
        Create a new habit.

        Args:
            name (str): Name of the habit.
            description (str): Description of the task.
            periodicity (str): Habit frequency: daily or weekly.
            created_at (str, optional): Creation timestamp in ISO format.
            completions (list, optional): List of completion timestamps.
        """
        if periodicity not in self.VALID_PERIODICITIES:
            raise ValueError("Periodicity must be 'daily' or 'weekly'.")

        self.name = name
        self.description = description
        self.periodicity = periodicity
        self.created_at = created_at or datetime.now().isoformat()
        self.completions = completions or []

    def complete(self, completed_at=None):
        """Mark the habit as completed at a specific date and time."""
        timestamp = completed_at or datetime.now().isoformat()
        self.completions.append(timestamp)

    def is_completed_in_period(self, period_start):
        """
        Check whether the habit was completed during a given period.

        Args:
            period_start (str): Start of the period in ISO format.

        Returns:
            bool: True if the habit was completed during the period.
        """
        start = datetime.fromisoformat(period_start)

        if self.periodicity == "daily":
            period_end = start + timedelta(days=1)
        else:
            period_end = start + timedelta(weeks=1)

        return any(
            start <= datetime.fromisoformat(completion) < period_end
            for completion in self.completions
        )

    def longest_streak(self):
        """
        Calculate the longest consecutive completion streak.

        Returns:
            int: The longest number of consecutive completed periods.
        """
        if not self.completions:
            return 0

        completion_dates = sorted(
            datetime.fromisoformat(completion).date()
            for completion in self.completions
        )

        if self.periodicity == "daily":
            periods = sorted(set(completion_dates))

        else:
            periods = sorted(
                set(
                    date - timedelta(days=date.weekday())
                    for date in completion_dates
                )
            )

        longest = 1
        current = 1

        period_length = (
            timedelta(days=1)
            if self.periodicity == "daily"
            else timedelta(weeks=1)
        )

        for previous, current_period in zip(periods, periods[1:]):
            if current_period - previous == period_length:
                current += 1
                longest = max(longest, current)
            else:
                current = 1

        return longest

    def to_dict(self):
        """Convert the habit into a dictionary for JSON storage."""
        return {
            "name": self.name,
            "description": self.description,
            "periodicity": self.periodicity,
            "created_at": self.created_at,
            "completions": self.completions,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Habit object from stored dictionary data."""
        return cls(
            name=data["name"],
            description=data.get("description", ""),
            periodicity=data["periodicity"],
            created_at=data.get("created_at"),
            completions=data.get("completions", [])
        )

    def __str__(self):
        """Return a readable representation of the habit."""
        return f"{self.name} ({self.periodicity})"