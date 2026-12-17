import json


class Habit:
    def __init__(self, name: str, checked: bool = False, count = 0):
        self._name = name
        self._checked = checked
        self._count = count

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str) -> None:
        self._name = name

    def get_checked(self) -> bool:
        return self._checked

    def set_checked(self, checked: bool) -> None:
        self._checked = checked

    def check_in(self) -> None:
        self._checked = True
        self._count += 1
    
    def get_count(self):
        return self._count
    
    def set_count(self, count: int):
        self._count = count
    

class HabitManager:
    def __init__(self, filename: str = "habits.json"):
        self._habits: list[Habit] = []
        self._day_count = 1
        self._filename = filename

    def get_habits(self) -> list[Habit]:
        return list(self._habits)

    def get_day_count(self) -> int:
        return self._day_count

    def nydag(self) -> None:
        self._day_count += 1

    def add_habit(self, habit: Habit) -> None:
        self._habits.append(habit)

    def clear_habits(self) -> None:
        self._habits.clear()

    def save_habits(self) -> None:
        data = {
            "day_count": self._day_count,
            "habits": [
                {"name": habit.get_name(), "checked": habit.get_checked(), "count": habit.get_count()}
                for habit in self._habits
            ],
        }
        with open(self._filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    def load_habits(self) -> None:
        try:
            with open(self._filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            self._habits = []
            return

        if isinstance(data, list):
            habits_data = data
            self._day_count = 1
        else:
            habits_data = data.get("habits", [])
            self._day_count = data.get("day_count", 1)

        self._habits = [
            Habit(item["name"], item.get("checked", False), item.get("count", 0))
            for item in habits_data
        ]
