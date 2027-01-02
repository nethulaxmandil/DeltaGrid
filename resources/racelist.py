import requests
from datetime import datetime, timezone


def local_time(utc_str):
    utc_dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
    return utc_dt.astimezone().replace(tzinfo=None)


def get_race_info():

    current_year = datetime.now().year

    try:
        response = requests.get(f"https://raw.githubusercontent.com/sportstimes/f1/main/_db/f1/{current_year}.json", timeout=10)
        race_list = response.json()["races"]
        request_error = False
    except:
        request_error = True

    if request_error == True:
        return "error"
    

    race_info = []


    for race in race_list:

        sessions = race["sessions"]

        race_dict = {

            "name": f"{race['name']} Grand Prix",

            "gp_dt": local_time(sessions["gp"]),

            "quali_dt": local_time(sessions["qualifying"]),

            "fp1_dt": local_time(sessions["fp1"]),

        }

        if "sprint" in sessions:

            race_dict["sprint_dt"] = local_time(sessions["sprint"])
                                                
            race_dict["sprint_quali_dt"] = local_time(sessions["sprintQualifying"])
            
            race_dict["is_sprint"] = True

        else:

            race_dict["fp2_dt"] = local_time(sessions["fp2"]),

            race_dict["fp3_dt"] = local_time(sessions["fp3"]),

            race_dict["is_sprint"] = False


        race_info.append(race_dict)

    return race_info



if __name__ == "__main__":
    print(get_race_info())
