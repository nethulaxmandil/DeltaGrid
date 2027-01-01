import requests
from datetime import datetime


current_year = datetime.now().year

try:
    response = requests.get(f"https://api.jolpi.ca/ergast/f1/{current_year}/constructorstandings/")
    constructor_standings = response.json()["MRData"]["StandingsTable"]["StandingsLists"][0]["ConstructorStandings"]
    request_error = False
except:
    request_error = True

team_colors = {
    "Alpine F1 Team": "#00A1E8",
    "Aston Martin": "#229971",
    "Audi": "#FF2D00",
    "Cadillac F1 Team": "#909090",
    "Ferrari": "#E80020",
    "Haas F1 Team": "#B6BABD",
    "McLaren": "#FF8000",
    "Mercedes": "#27F4D2",
    "RB F1 Team": "#6692FF",
    "Red Bull": "#3671C6",
    "Williams": "#1868DB"
}

def get_cons_info():

    if request_error == True:
        return "error"

    cons_info = []

    for cons in constructor_standings:

        con_dict = {
        "name": cons["Constructor"]["name"],
        "points": cons["points"],
        "position": cons["position"],
        "colour": team_colors.get(cons["Constructor"]["name"], "#FFFFFF")
        }

        cons_info.append(con_dict)

    return cons_info


if __name__ == "__main__":
    print(get_cons_info())


