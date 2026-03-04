from datetime import datetime


class Habit:

    def __init__(self, name, periodicity):
        self.name = name
        self.periodicity = periodicity
        self.created_at = datetime.now()
        self.completions = []

    def add_completion(self):
        completion_time = datetime.now()
        self.completions.append(completion_time)


if __name__ == "__main__":
    habit = Habit("Read book", "daily")
    habit.add_completion()

    print("Habit:", habit.name)
    print("Periodicity:", habit.periodicity)
    print("Created at:", habit.created_at)
    print("Completions:", habit.completions)
