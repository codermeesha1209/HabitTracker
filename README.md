# Habit Tracking App

A command-line habit tracking application developed in Python for the course **Object Oriented and Functional Programming with Python (DLBDSOOFPP01)** at the International University of Applied Sciences.

## Project Overview

This application allows users to create, manage, complete and analyse recurring habits. It supports both **daily** and **weekly** habits and calculates consecutive habit streaks.

The application uses:

- **Python 3.7+**
- **Object-oriented programming** for the `Habit` class and habit management
- **Functional programming** for habit analytics
- **JSON** for persistent data storage
- **Command-line interface (CLI)** for user interaction
- **pytest** for unit testing

## Project Structure

```text
HabitTracker/
│
├── habit.py              # Habit class and streak calculation
├── tracker.py            # Habit management
├── storage.py             # JSON persistence
├── analytics.py           # Functional analytics
├── main.py                # Command-line interface
├── seed_data.py           # Five predefined habits and example data
│
├── data/
│   └── habits.json        # Persisted habit data
│
├── tests/
│   ├── test_habit.py
│   └── test_analytics.py
│
└── README.md
```

## Requirements

- Python 3.7 or later
- `pytest` for running the test suite

The application itself uses Python's standard library for its main functionality.

## Installation

Clone or download the repository:

```bash
git clone https://github.com/codermeesha1209/HabitTracker.git
cd HabitTracker
```

Create and activate a virtual environment:

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install pytest:

```bash
python -m pip install pytest
```

## Running the Application

Start the application with:

```bash
python main.py
```

The application opens a command-line menu:

```text
=================================
       HABIT TRACKING APP
=================================
1. View habits
2. Create habit
3. Complete habit
4. Delete habit
5. Analyse habits
6. Save and exit
=================================
```

Select an option by entering the corresponding number.

## Main Features

### View Habits

Displays the habits currently tracked by the application, including their periodicity and tracking information.

### Create Habit

Allows the user to create a new habit by providing:

- Habit name
- Task description
- Periodicity (`daily` or `weekly`)

The creation date is recorded automatically.

### Complete Habit

Allows the user to mark a habit as completed. The application records the completion date and time.

### Delete Habit

Removes a habit from the tracker.

### Analyse Habits

The analytics functionality provides:

- All currently tracked habits
- Habits grouped by periodicity
- Longest streak across all habits
- Longest streak for an individual habit

The analytics module uses functional programming techniques such as `filter()`, `reduce()` and `max()`.

## Predefined Habits

The application includes five predefined habits for demonstration and testing:

- Exercise — daily
- Read — daily
- Drink Water — daily
- Clean Room — weekly
- Plan Week — weekly

The predefined habits contain example tracking data covering a four-week period.

## Data Persistence

Habit information is stored in:

```text
data/habits.json
```

The application loads existing habit data when it starts and saves changes when the user selects **Save and exit**.

This allows habit information and completion history to persist between application sessions.

## Running the Tests

Make sure the virtual environment is activated and run:

```bash
python -m pytest
```
