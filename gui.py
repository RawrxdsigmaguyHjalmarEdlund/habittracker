from nicegui import ui
from models import Habit, HabitManager

manager = HabitManager()
manager.load_habits()


@ui.refreshable
def visa_vanor():
    habits = manager.get_habits()
    if not habits:
        ui.label("Du har inga vanor ännu.")
        return

    for i, habit in enumerate(habits, start=1):
        status = "klar" if habit.get_checked() else "inte klar"
        ui.label(f"{i}. {habit.get_name()} ({status}) {habit.get_count()}")


def nyvana():
    name = (name_input.value).strip()
    if not name:
        ui.notify("Vanans namn får inte vara tomt.", type="warning")
        return

    manager.add_habit(Habit(name))
    manager.save_habits()
    name_input.value = ""
    visa_vanor.refresh()


def nydag():
    for habit in manager.get_habits():
        habit.set_checked(False)
    manager.save_habits()
    visa_vanor.refresh()

with ui.row().classes('items-center'):
    ui.button('Lägg till vana', on_click=nyvana)
    ui.button('Nästa dag ⏭️', on_click=nydag)

visa_vanor()
name_input = ui.input("Skriv en vana:")

ui.run()