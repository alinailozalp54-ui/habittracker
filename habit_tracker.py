import json
from datetime import datetime
from typing import List, Optional
from habit import Habit
from analytics import longest_streak_for_habit, longest_streak_all

def dt_to_str(dt: datetime) -> str:
    return dt.isoformat()


def str_to_dt(s: str) -> datetime:
    return datetime.fromisoformat(s)


class HabitTracker:
    def __init__(self, storage_path: str = "habits.json"):
        self.storage_path = storage_path
        self.habits: List[Habit] = []
        self.load_habits()

    def create_habit(self, name: str, periodicity: str) -> Habit:
        habit = Habit(name, periodicity)
        self.habits.append(habit)
        self.save_habits()
        return habit

    def list_habits(self) -> None:
        for habit in self.habits:
            print(habit.name, "-", habit.periodicity)

    def find_habit_by_name(self, name: str) -> Optional[Habit]:
        for habit in self.habits:
            if habit.name == name:
                return habit
        return None

    def complete_habit(self, name: str) -> bool:
        habit = self.find_habit_by_name(name)
        if habit is None:
            return False
        habit.add_completion()   # habit.py içindeki method
        self.save_habits()
        return True

    def delete_habit(self, name: str) -> bool:
        habit = self.find_habit_by_name(name)
        if habit is None:
            return False
        self.habits.remove(habit)
        self.save_habits()
        return True

    def save_habits(self) -> None:
        data = []
        for habit in self.habits:
            data.append({
                "name": habit.name,
                "periodicity": habit.periodicity,
                "created_at": dt_to_str(habit.created_at),
                "completions": [dt_to_str(c) for c in habit.completions],
            })

        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_habits(self) -> None:
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.habits = []
            for h in data:
                habit = Habit(h["name"], h["periodicity"])

                # created_at yükle
                if "created_at" in h and h["created_at"]:
                    habit.created_at = str_to_dt(h["created_at"])

                # completions yükle
                habit.completions = [str_to_dt(x) for x in h.get("completions", [])]

                self.habits.append(habit)

        except FileNotFoundError:
            self.habits = []
        except json.JSONDecodeError:
            # habits.json bozuk/boşsa
            self.habits = []


if __name__ == "__main__":
    tracker = HabitTracker()

    print("Loaded habits:")
    tracker.list_habits()

    tracker.complete_habit("Read book")
    print("Completed Read book")

    habit = tracker.find_habit_by_name("Read book")

    print("Longest streak (Read book):", longest_streak_for_habit(habit))
    print("Longest streak (all habits):", longest_streak_all(tracker.habits))