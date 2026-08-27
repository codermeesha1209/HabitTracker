from datetime import datetime, timedelta

from habit import Habit


def create_predefined_habits():
    """Create five predefined habits with four weeks of sample data."""

    start_date = datetime(2026, 7, 27, 8, 0, 0)

    habits = [
        Habit(
            "Exercise",
            "Complete a workout or physical activity.",
            "daily",
            created_at=start_date.isoformat(),
            completions=[]
        ),
        Habit(
            "Read",
            "Read for at least 20 minutes.",
            "daily",
            created_at=start_date.isoformat(),
            completions=[]
        ),
        Habit(
            "Drink Water",
            "Drink enough water during the day.",
            "daily",
            created_at=start_date.isoformat(),
            completions=[]
        ),
        Habit(
            "Clean Room",
            "Clean and organize the room.",
            "weekly",
            created_at=start_date.isoformat(),
            completions=[]
        ),
        Habit(
            "Plan Week",
            "Review tasks and plan the upcoming week.",
            "weekly",
            created_at=start_date.isoformat(),
            completions=[]
        )
    ]

    # Four weeks of example completion data.
    for day in range(28):
        current_date = start_date + timedelta(days=day)

        # Exercise: completed on most days.
        if day not in (4, 11, 18, 25):
            habits[0].complete(
                (current_date + timedelta(hours=1)).isoformat()
            )

        # Reading: completed on selected days.
        if day not in (3, 8, 14, 20, 27):
            habits[1].complete(
                (current_date + timedelta(hours=2)).isoformat()
            )

        # Drinking water: completed every day.
        habits[2].complete(
            (current_date + timedelta(hours=3)).isoformat()
        )

        # Weekly habits: complete once during each week.
        if day in (0, 7, 14, 21):
            habits[3].complete(
                (current_date + timedelta(hours=4)).isoformat()
            )

        if day in (1, 8, 15, 22):
            habits[4].complete(
                (current_date + timedelta(hours=5)).isoformat()
            )

    return habits