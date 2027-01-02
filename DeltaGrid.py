import sys
import time
import os
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.align import Align
from rich import box
from datetime import datetime, timedelta

console = Console()
with console.status(f"[bold yellow]Fetching {datetime.now().year} F1 data, please wait[/bold yellow]", spinner="point", spinner_style="yellow"):
    from resources.racelist import get_race_info
    from resources.driverstanding import get_driver_info
    from resources.constanding import get_cons_info
    race_info = get_race_info()
    driver_info = get_driver_info()
    cons_info = get_cons_info()



key = "h"
pre_key = "h"


def clear_screen():
    if os.name == "nt":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run("clear", shell=True)

error_msg = None
no_standing_data = False

if race_info == "error":
    error_msg = "Error fetching data. Please check your internet connection or the API status."
elif race_info and "error" in (driver_info, cons_info):
    no_standing_data = True

if error_msg:
    console.print(
        Panel(
            Align.center(error_msg, style="bold red"),
            box=box.ROUNDED,
            border_style="bright_black",
            width=70,
        )
    )
    with console.status("[dim]Closing the program[/dim]", spinner="point", spinner_style="dim"):
        time.sleep(2.5)
    sys.exit()
    

# datetime(2026, 1, 25, 1, 30).astimezone()
# datetime(2026, 12, 25, 5, 30).astimezone()
# datetime.now().astimezone()
# Find the next race
next_race = None
for race in race_info:
    if race["gp_dt"] + timedelta(hours=2) > datetime.now():
        next_race = race
        break


def get_time(prompt):
    return next_race[prompt].strftime("%I:%M %p")


def get_day(prompt):
    return next_race[prompt].strftime("%d %a")


def make_header():
    if key == "h" and next_race is not None:
        header_text = f"[bold sky_blue2]🏆 DELTAGRID F1 🏆[/bold sky_blue2]  |  [green]{next_race['name']}[/green] [white]({next_race['fp1_dt'].strftime('%b %d')} - {next_race['gp_dt'].strftime('%b %d')})[/white]"
    else:
        header_text = "[bold sky_blue2]🏆 DELTAGRID F1 🏆[/bold sky_blue2]"
    return Panel(
        Align.center(
            header_text
        ),
        box=box.ROUNDED,
        border_style="bright_black",
        width=70,
    )


def make_navigation_panel():
    row = ""
    if key != "h":
        row += "[green][H][/green] Home | "
    if key != "d":
        row += "[green][D][/green] Driver Standings | "
    if key != "c":
        row += "[green][C][/green] Constructor Standings | "
    row += "[green][Q][/green] Quit"
    return Panel(
        Align.center(
            row, style= "bold white"
        ),
        box=box.ROUNDED,
        border_style="bright_black",
        width=70,
    )


def make_panel(content, title):
    return Panel(
        content,
        title=f"[bold yellow]{title}[/bold yellow]",
        title_align="left",
        box=box.ROUNDED,
        border_style="bright_black",
        width=70,
    )



schedule_table = Table(show_header=False, box=None, padding=(0, 1))

if next_race is not None:
    sessions = [(get_time("fp1_dt"), get_day("fp1_dt"), "Free Practice 1")]

    if next_race["is_sprint"]:
        sessions.extend(
            [
                (get_time("sprint_quali_dt"),get_day("sprint_quali_dt"),"Sprint Qualifying",),
                (get_time("sprint_dt"), get_day("sprint_dt"), "Sprint Race"),
            ]
        )
    else:
        sessions.extend(
            [
                (get_time("fp2_dt"), get_day("fp2_dt"), "Free Practice 2"),
                (get_time("fp3_dt"), get_day("fp3_dt"), "Free Practice 3"),
            ]
        )

    sessions.extend(
        [
            (get_time("quali_dt"), get_day("quali_dt"), "Qualifying"),
            (get_time("gp_dt"), get_day("gp_dt"), "Grand Prix Race"),
        ]
    )


    for timee, day, name in sessions:
        session_style = (
            "bold white" if name in ("Qualifying", "Grand Prix Race") else "white"
        )
        schedule_table.add_row(
            f"[{session_style}]{timee}[/{session_style}]",
            "[bright_black]|[/bright_black]",
            f"[{session_style}]{day}[/{session_style}]",
            "[bright_black]|[/bright_black]",
            f"[{session_style}]{name}[/{session_style}]",
        )

else:
    schedule_table.add_row(
        f"No upcoming races for the {datetime.now().year} season.", style="bold grey62"
    )

schedule_panel = make_panel(schedule_table, "SESSION SCHEDULE")


def driver_panel(driver_info, title):

    drivers_table = Table(show_header=False, box=None, padding=(0, 1))

    if not no_standing_data:
        for driver in driver_info:
            pos_style = "bold yellow" if driver["position"] == "1" else "bold white"
            rest_style = "bold white" if driver["position"] == "1" else "white"
            drivers_table.add_row(
                f"[{pos_style}]P{driver['position']}[/{pos_style}]",
                f"[{rest_style}]#{int(driver['num']):02d}[/{rest_style}]",
                f"[{rest_style}]{driver['name']}[/{rest_style}]",
                "[bright_black]|[/bright_black]",
                f"[{rest_style}]{driver['constructor']}[/{rest_style}]",
                "[bright_black]|[/bright_black]",
                Align.right(f"[{rest_style}]{driver['points']} pts[/{rest_style}]"),
            )
    else:
        drivers_table.add_row(f"No driver standings yet for the {datetime.now().year} season.", style="bold grey62")

    return make_panel(drivers_table, title)


def constructor_panel(cons_info, title):

    constructors_table = Table(show_header=False, box=None, padding=(0, 1))

    if not no_standing_data:
        for con in cons_info:
            pos_style = "bold yellow" if con["position"] == "1" else "bold white"
            rest_style = "bold white" if con["position"] == "1" else "white"
            constructors_table.add_row(
                f"[{pos_style}]P{con['position']}[/{pos_style}]",
                f"[{rest_style}]{con['name']:<10}[/{rest_style}]",
                "[bright_black]|[/bright_black]",
                Align.right(f"[{rest_style}]{con['points']} pts[/{rest_style}]"),
            )
    else:
        constructors_table.add_row(f"No constructor standings yet for the {datetime.now().year} season.", style="bold grey62")

    return make_panel(constructors_table, title)

drivers_panel = driver_panel(driver_info[:3], "DRIVER TOP 3")
constructors_panel = constructor_panel(cons_info[:3], "CONSTRUCTOR TOP 3")
if not no_standing_data: 
    full_drivers_panel = driver_panel(driver_info, "FULL DRIVER STANDINGS")
    full_constructors_panel = constructor_panel(cons_info, "FULL CONSTRUCTOR STANDINGS")



def main():
    global key, pre_key
    
    clear_screen()
    console.print(make_header())
    console.print(schedule_panel)
    console.print(drivers_panel)
    console.print(constructors_panel)
    console.print(make_navigation_panel())

    while True:
        key = console.input("[bold blue] > [/bold blue]").strip().lower()

        if key == "q":
            console.print("\n[bold green] Thanks for using DeltaGrid.[/bold green]")
            sys.exit()

        if key not in ("h", "d", "c"):
            console.print("[bold red] Invalid input.[/bold red]")
            continue

        if key == pre_key:
            console.print("[bold yellow] Already there.[/bold yellow]")
            continue

        if key in ("d", "c") and no_standing_data:
            console.print("[bold yellow] No standings yet. The season hasn't started.[/bold yellow]")
            continue

        clear_screen()
        console.print(make_header())

        if key == "h" and pre_key != "h":
            pre_key = key
            console.print(schedule_panel)
            console.print(drivers_panel)
            console.print(constructors_panel)

        elif key == "d":
            pre_key = key
            console.print(full_drivers_panel)

        elif key == "c":
            pre_key = key
            console.print(full_constructors_panel)

        console.print(make_navigation_panel())



if __name__ == "__main__":
    main()
