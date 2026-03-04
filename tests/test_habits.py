import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
from habit import Habit
from habit_tracker import HabitTracker
from analytics import longest_streak_for_habit


def test_habit_completion():
    habit = Habit("Test Habit", "daily")
    habit.add_completion()
    assert len(habit.completions) == 1


def test_create_habit():
    tracker = HabitTracker("test.json")
    tracker.create_habit("Reading", "daily")

    assert any(h.name == "Reading" for h in tracker.habits)


def test_complete_habit():
    tracker = HabitTracker("test.json")
    tracker.create_habit("Reading", "daily")

    tracker.complete_habit("Reading")

    habit = tracker.find_habit_by_name("Reading")
    assert len(habit.completions) >= 1


def test_longest_streak():
    habit = Habit("Test", "daily")
    habit.add_completion()
    habit.add_completion()

    streak = longest_streak_for_habit(habit)

    assert streak >= 1