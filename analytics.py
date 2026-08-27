from functools import reduce


def get_all_habits(habits):
    """Return a list containing all currently tracked habits."""
    return list(habits)


def get_habits_by_periodicity(habits, periodicity):
    """Return all habits with the specified periodicity."""
    return list(
        filter(
            lambda habit: habit.periodicity == periodicity,
            habits
        )
    )


def get_longest_streak(habits):
    """Return the longest streak across all defined habits."""
    if not habits:
        return 0

    return reduce(
        lambda longest, habit: max(longest, habit.longest_streak()),
        habits,
        0
    )


def get_longest_streak_for_habit(habit):
    """Return the longest streak for a specific habit."""
    return habit.longest_streak()