from habit import Habit
from analytics import (
    get_all_habits,
    get_habits_by_periodicity,
    get_longest_streak,
    get_longest_streak_for_habit,
)

def test_get_all_habits():
    habits = [
        Habit("Exercise", "Workout", "daily"),
        Habit("Clean Room", "Clean the room", "weekly"),
    ]

    result = get_all_habits(habits)

    assert result == habits
    assert len(result) == 2

from analytics import get_habits_by_periodicity


def test_get_habits_by_periodicity():
    habits = [
        Habit("Exercise", "Workout", "daily"),
        Habit("Read", "Read a book", "daily"),
        Habit("Clean Room", "Clean the room", "weekly"),
    ]

    result = get_habits_by_periodicity(habits, "daily")

    assert len(result) == 2
    assert result[0].name == "Exercise"
    assert result[1].name == "Read"

def test_get_longest_streak():
    habits = [
        Habit(
            "Exercise",
            "Workout",
            "daily",
            completions=[
                "2026-08-01T10:00:00",
                "2026-08-02T10:00:00",
                "2026-08-03T10:00:00",
            ],
        ),
        Habit(
            "Read",
            "Read a book",
            "daily",
            completions=[
                "2026-08-01T10:00:00",
                "2026-08-02T10:00:00",
            ],
        ),
    ]

    result = get_longest_streak(habits)

    assert result == 3


def test_get_longest_streak_for_habit():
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

    result = get_longest_streak_for_habit(habit)

    assert result == 3