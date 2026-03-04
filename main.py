from habit_tracker import HabitTracker
from analytics import (
    list_all_habits,
    list_habits_by_periodicity,
    longest_streak_all,
    longest_streak_for_habit,
)


def print_menu():
    print("\n=== Habit Tracker CLI ===")
    print("1) List all habits")
    print("2) List habits by periodicity (daily/weekly)")
    print("3) Create habit")
    print("4) Complete habit")
    print("5) Delete habit")
    print("6) Longest streak (all habits)")
    print("7) Longest streak (specific habit)")
    print("0) Exit")


def main():
    tracker = HabitTracker()

    while True:
        print_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            tracker.list_habits()

        elif choice == "2":
            p = input("Enter periodicity (daily/weekly): ").strip()
            habits = list_habits_by_periodicity(tracker.habits, p)
            for h in habits:
                print(h.name, "-", h.periodicity)

        elif choice == "3":
            name = input("Habit name: ").strip()
            p = input("Periodicity (daily/weekly): ").strip()
            tracker.create_habit(name, p)
            print("Habit created.")

        elif choice == "4":
            name = input("Habit name to complete: ").strip()
            ok = tracker.complete_habit(name)
            print("Completed." if ok else "Habit not found.")

        elif choice == "5":
            name = input("Habit name to delete: ").strip()
            ok = tracker.delete_habit(name)
            print("Deleted." if ok else "Habit not found.")

        elif choice == "6":
            print("Longest streak (all habits):", longest_streak_all(tracker.habits))

        elif choice == "7":
            name = input("Habit name: ").strip()
            h = tracker.find_habit_by_name(name)
            if h is None:
                print("Habit not found.")
            else:
                print("Longest streak:", longest_streak_for_habit(h))

        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()