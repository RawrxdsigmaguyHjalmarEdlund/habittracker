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
        ui.label(f"{i}. {habit.get_name()} ({status})  🔥{habit.get_count()}🔥")

        def checka_in(target_habit=habit):
            if target_habit.get_checked():
                ui.notify("Vanans är redan klar idag.", type="warning")
                return

            target_habit.check_in()
            manager.save_habits()
            visa_vanor.refresh()

        ui.button('Cheka av ✅', on_click=checka_in)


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
    manager.nydag()
    for habit in manager.get_habits():
            if habit.get_checked() == False:
                habit.set_count(0)
    for habit in manager.get_habits():
        habit.set_checked(False)
    manager.save_habits()
    visa_dag.refresh()
    visa_vanor.refresh()


@ui.refreshable
def visa_dag():
    ui.label(f"Dag: {manager.get_day_count()}")


with ui.row().classes('items-center'):
    ui.button('Lägg till vana', on_click=nyvana)
    ui.button('Nästa dag ⏭️', on_click=nydag)

visa_dag()
visa_vanor()
name_input = ui.input("Skriv en vana:")

ui.run()