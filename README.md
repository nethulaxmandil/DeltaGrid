# 🏆 DeltaGrid F1

A clean, terminal-based Formula 1 dashboard built with Python and [Rich](https://github.com/Textualize/rich). DeltaGrid displays the upcoming Grand Prix weekend schedule alongside the current Top 3 Drivers and Constructors standings directly in your CLI.

![DeltaGrid Dashboard Preview](images/preview_v2.png)

## ✨ Features

- **Upcoming Race Weekend Schedule:** Automatically detects the next Grand Prix on the calendar and formats session dates and times cleanly.
- **Sprint Weekend Support:** Dynamically switches between standard practice sessions (`FP1`, `FP2`, `FP3`) and Sprint formats (`FP1`, `Sprint Qualifying`, `Sprint Race`).
- **Championship Standings:** Displays the current **Driver Top 3** (position, car number, driver name, team, and points) and **Constructor Top 3**.
- **Styled Terminal UI:** Uses rounded panels, aligned tables, and color-coded highlights powered by `rich`.

## 📁 Project Structure

```text
DeltaGrid/
├── DeltaGrid.py            # Main entry point
├── resources/
│   ├── constanding.py      # Constructor standings data fetcher
│   ├── driverstanding.py   # Driver standings data fetcher
│   └── racelist.py         # Race calendar and session schedule fetcher
├──images/
├── requirements.txt
└── .gitignore