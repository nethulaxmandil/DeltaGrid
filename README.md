# 🏆 DeltaGrid F1

DeltaGrid F1 is a terminal dashboard for Formula 1 fans who want the essentials without opening a browser or scrolling through apps. Launch it and you'll see which Grand Prix is coming up next, along with the full weekend schedule converted to your local time, so there's no time zone maths before lights out. It handles both regular and sprint weekends, showing the right sessions for each.

You can also keep up with the championship. The home screen highlights the top three drivers and constructors and a single keypress brings up the full driver or constructor standings. Everything is laid out in clean, colourful panels using the Rich library, making it quick to read and easy to navigate.

## Screenshot

![DeltaGrid F1 home screen](assets/preview_v2.png)

## Features

- **Next race at a glance:** the Grand Prix name and weekend dates
- **Session schedule:** practice, qualifying and race times in your local time zone
- **Sprint weekend support:** shows Sprint Qualifying and the Sprint Race when there is one
- **Driver standings:** top 3 on the home screen, plus the full table
- **Constructor standings:** top 3 on the home screen, plus the full table
- **Clean interface:** built with [Rich](https://github.com/Textualize/rich)

## Download & Installation

> Requires an internet connection to fetch live F1 data.

### Option 1: Standalone Executable (Windows)
No Python required just download and run:
1. Go to the [Releases](https://github.com/nethulaxmandil/DeltaGrid/releases) page.
2. Download `DeltaGrid.exe` from the latest release.
3. Double-click to run (best viewed in Windows Terminal or WezTerm for full emoji support).

### Option 2: Run from Source
Requires Python 3.x:
```bash
git clone https://github.com/nethulaxmandil/DeltaGrid.git
cd DeltaGrid
pip install -r requirements.txt
python DeltaGrid.py
```

## Usage

Type a letter and press Enter:

| Key | Action |
|-----|--------|
| `H` | Home (schedule and driver/constructor top 3) |
| `D` | Full driver standings |
| `C` | Full constructor standings |
| `Q` | Quit |

## Project Structure

```
├── DeltaGrid.py            # Main app
├── resources/
│   ├── __init__.py
│   ├── constanding.py      # Constructor standings data
│   ├── driverstanding.py   # Driver standings data
│   └── racelist.py         # Race schedule data
├── assets/
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Sources
- **Session Times & Calendar:** [sportstimes/f1](https://github.com/sportstimes/f1)
- **Standings & Results:** [Jolpica F1 API](https://github.com/jolpica/jolpica-f1)
