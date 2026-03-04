from datetime import timedelta, date
from typing import List
from habit import Habit


def list_all_habits(habits: List[Habit]) -> List[Habit]:
    return habits


def list_habits_by_periodicity(habits: List[Habit], periodicity: str) -> List[Habit]:
    return [h for h in habits if h.periodicity == periodicity]


def _period_start(d: date, periodicity: str) -> date:
    """
    Convert a date to the start of its period.
    - daily: the same day
    - weekly: Monday of that week
    """
    if periodicity == "daily":
        return d
    if periodicity == "weekly":
        return d - timedelta(days=d.weekday())  # Monday
    raise ValueError("periodicity must be 'daily' or 'weekly'")


def _sorted_unique_period_starts(habit: Habit) -> List[date]:
    starts = [_period_start(c.date(), habit.periodicity) for c in habit.completions]
    return sorted(set(starts))


def longest_streak_for_habit(habit: Habit) -> int:
    """
    Returns the longest run streak (number of consecutive periods with >=1 completion).
    """
    periods = _sorted_unique_period_starts(habit)
    if not periods:
        return 0

    step = timedelta(days=1) if habit.periodicity == "daily" else timedelta(days=7)

    longest = 1
    current = 1

    for i in range(1, len(periods)):
        if periods[i] - periods[i - 1] == step:
            current += 1
        else:
            current = 1
        longest = max(longest, current)

    return longest


def longest_streak_all(habits: List[Habit]) -> int:
    """
    Returns the longest streak among all habits.
    """
    if not habits:
        return 0
    return max(longest_streak_for_habit(h) for h in habits)