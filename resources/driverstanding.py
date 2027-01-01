import requests
from datetime import datetime


current_year = datetime.now().year

try:
    response = requests.get(f"https://api.jolpi.ca/ergast/f1/{current_year}/driverstandings/")
    driver_standings = response.json()["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]
    request_error = False
except:
    request_error = True


def get_driver_info():

    if request_error == True:
        return "error"

    driver_info = []

    for driver in driver_standings:

        first_name = str(driver["Driver"]["givenName"]).split()

        driver_dict = {
            "name": f"{first_name[-1]} {driver["Driver"]["familyName"]}",
            "num": driver["Driver"].get("permanentNumber"),
            "points": driver["points"],
            "constructor": str(driver["Constructors"][0]["name"]),
            "position": driver["position"],
        }

        driver_info.append(driver_dict)

    return driver_info


if __name__ == "__main__":
    print(get_driver_info())