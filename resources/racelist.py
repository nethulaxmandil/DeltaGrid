import requests
from datetime import datetime, timezone


current_year = datetime.now().year

try:
    response = requests.get(f"https://api.jolpi.ca/ergast/f1/{current_year}/races/")
    race_list = response.json()["MRData"]["RaceTable"]["Races"]
    request_error = True
except:
    request_error = False




def get_race_info():

    if request_error == False:
        return "error"
    

    race_info = []


    for race in race_list:

        race_dict = {

            "name": race["raceName"],
            "race_dt": time_zone_con(race["date"], race["time"]),
        
            "quali_dt": time_zone_con(
            race["Qualifying"]["date"], race["Qualifying"]["time"]
            ),

            "fp1_dt": time_zone_con(
            race["FirstPractice"]["date"], race["FirstPractice"]["time"]
            ),
        }

        if "Sprint" in race:

            race_dict["sprint_dt"] = time_zone_con(
                race["Sprint"]["date"], race["Sprint"]["time"]
            )
            race_dict["sprint_quali_dt"] = time_zone_con(
                race["SprintQualifying"]["date"], race["SprintQualifying"]["time"]
            )
            race_dict["is_sprint"] = True

        else:

            race_dict["fp2_dt"] = time_zone_con(
                race["SecondPractice"]["date"], race["SecondPractice"]["time"]
            )
            race_dict["fp3_dt"] = time_zone_con(
                race["ThirdPractice"]["date"], race["ThirdPractice"]["time"]
            )
            race_dict["is_sprint"] = False


        race_info.append(race_dict)

    return race_info



def time_zone_con(date_str, time_str):
    utc_dt = datetime.strptime(
        f"{date_str} {time_str.rstrip('Z')}", "%Y-%m-%d %H:%M:%S"
    ).replace(tzinfo=timezone.utc)
    local_dt = utc_dt.astimezone()
    return local_dt



if __name__ == "__main__":
    print(get_race_info())
