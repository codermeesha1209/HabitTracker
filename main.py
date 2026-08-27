from analytics import (
    get_all_habits,
    get_habits_by_periodicity,
    get_longest_streak,
    get_longest_streak_for_habit
)
from seed_data import create_predefined_habits
from storage import Storage
from tracker import HabitTracker


def display_habits(habits):
    """Display a list of habits in a readable format."""
    if not habits:
        print("\nNo habits found.")
        return

    print("\n========== HABITS ==========")

    for index, habit in enumerate(habits, start=1):
        print(f"{index}. {habit.name}")
        print(f"   Description: {habit.description}")
        print(f"   Periodicity: {habit.periodicity}")
        print(f"   Created: {habit.created_at}")
        print(f"   Completions: {len(habit.completions)}")
        print(f"   Longest streak: {habit.longest_streak()}")
        print()


def create_habit(tracker):
    """Ask the user for information and create a new habit."""
    print("\n========== CREATE HABIT ==========")

    name = input("Habit name: ").strip()
    description = input("Description: ").strip()

    while True:
        periodicity = input("Periodicity (daily/weekly): ").strip().lower()

        if periodicity in ("daily", "weekly"):
            break

        print("Invalid periodicity. Please enter 'daily' or 'weekly'.")

    try:
        habit = tracker.create_habit(
            name,
            description,
            periodicity
        )

        print(f"\nHabit '{habit.name}' created successfully.")

    except ValueError as error:
        print(f"\nError: {error}")


def complete_habit(tracker):
    """Mark a selected habit as completed."""
    print("\n========== COMPLETE HABIT ==========")

    name = input("Enter the habit name: ").strip()

    if tracker.complete_habit(name):
        print(f"'{name}' completed successfully.")
    else:
        print(f"Habit '{name}' was not found.")


def delete_habit(tracker):
    """Delete a habit selected by the user."""
    print("\n========== DELETE HABIT ==========")

    name = input("Enter the habit name: ").strip()

    if tracker.delete_habit(name):
        print(f"Habit '{name}' deleted successfully.")
    else:
        print(f"Habit '{name}' was not found.")


def analyse_habits(tracker):
    """Provide the required habit analytics."""
    habits = tracker.get_all_habits()

    print("\n========== HABIT ANALYTICS ==========")

    print("\n1. All currently tracked habits:")
    all_habits = get_all_habits(habits)

    if all_habits:
        for habit in all_habits:
            print(f"   - {habit.name} ({habit.periodicity})")
    else:
        print("   No habits tracked.")

    print("\n2. Daily habits:")
    daily_habits = get_habits_by_periodicity(habits, "daily")

    for habit in daily_habits:
        print(f"   - {habit.name}")

    if not daily_habits:
        print("   No daily habits.")

    print("\n3. Weekly habits:")
    weekly_habits = get_habits_by_periodicity(habits, "weekly")

    for habit in weekly_habits:
        print(f"   - {habit.name}")

    if not weekly_habits:
        print("   No weekly habits.")

    print(
        f"\n4. Longest streak overall: "
        f"{get_longest_streak(habits)} periods"
    )

    if habits:
        print("\n5. Longest streak for a selected habit:")

        for habit in habits:
            print(
                f"   - {habit.name}: "
                f"{get_longest_streak_for_habit(habit)} periods"
            )


def initialise_tracker(storage):
    """Load existing habits or create the predefined habits."""
    habits = storage.load()

    if not habits:
        habits = create_predefined_habits()
        storage.save(habits)
        print("Predefined habits loaded.")

    return HabitTracker(habits)


def main():
    """Run the Habit Tracking Application."""
    storage = Storage()
    tracker = initialise_tracker(storage)

    while True:
        print("\n=================================")
        print("       HABIT TRACKING APP")
        print("=================================")
        print("1. View habits")
        print("2. Create habit")
        print("3. Complete habit")
        print("4. Delete habit")
        print("5. Analyse habits")
        print("6. Save and exit")
        print("=================================")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_habits(tracker.get_all_habits())

        elif choice == "2":
            create_habit(tracker)

        elif choice == "3":
            complete_habit(tracker)

        elif choice == "4":
            delete_habit(tracker)

        elif choice == "5":
            analyse_habits(tracker)

        elif choice == "6":
            storage.save(tracker.get_all_habits())
            print("\nYour habits have been saved.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select an option from 1 to 6.")


if __name__ == "__main__":
    main()