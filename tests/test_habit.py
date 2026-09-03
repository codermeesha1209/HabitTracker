from habit import Habit


def test_daily_habit_longest_streak():
    habit = Habit(
        "Exercise",
        "Workout",
        "daily",
        completions=[
            "2026-08-01T10:00:00",
            "2026-08-02T10:00:00",
            "2026-08-03T10:00:00",
            "2026-08-05T10:00:00",
        ],
    )

    assert habit.longest_streak() == 3


def test_weekly_habit_longest_streak():
    habit = Habit(
        "Plan Week",
        "Plan the upcoming week",
        "weekly",
        completions=[
            "2026-07-27T10:00:00",
            "2026-08-03T10:00:00",
            "2026-08-10T10:00:00",
        ],
    )

    assert habit.longest_streak() == 3

def test_complete_records_completion():
        habit = Habit(
            "Exercise",
            "Workout",
            "daily"
        )

        habit.complete("2026-08-20T10:00:00")

        assert "2026-08-20T10:00:00" in habit.completions