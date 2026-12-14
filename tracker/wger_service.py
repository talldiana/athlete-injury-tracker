import requests
from tracker.models import Exercise #imports exercise model

BASE_URL = "https://wger.de/api/v2"


def fetch_exercises_by_body_part(body_part: str) -> list: #expects a string but returns a list
    """
    Fetches exercises from Wger API with names and descriptions.
    Uses the exerciseinfo endpoint which returns full details.
    """
    try:
        response = requests.get(
            f"{BASE_URL}/exerciseinfo/",
            params={
                "format": "json",
                "language": 2,  #english
                "limit": 50,
            }
        )
        #response.raise_for_status()
        data = response.json() #converts the API response text into a python dictionary

        exercises = []
        for item in data.get("results"):
            # extracting english name
            name = ""
            description = ""

            #beacuse each exercise has many translations, we only need to get the english one
            for translation in item.get("translations"):
                if translation.get("language") == 2:  #english
                    name = translation.get("name", "")
                    description = translation.get("description", "")
                    break

            if name:  #only add if we got a name, some entries are empty
                exercises.append({
                    "wger_id": item["id"],
                    "name": name,
                    "description": description,
                    "body_part": item.get("category", {}).get("name", ""),
                })

        return exercises

    except requests.exceptions.ConnectionError:
        print("Could not connect to Wger API")
        return []

#-----------------------------
def save_exercises_to_db(body_part: str) -> list:
    exercises_data = fetch_exercises_by_body_part(body_part)

    if not exercises_data:  # if fetch failed, return empty list
        return []

    saved_exercises = []

    for data in exercises_data:
        try:
            exercise = Exercise.objects.get(wger_id=data["wger_id"])
        except Exercise.DoesNotExist:
            exercise = Exercise.objects.create(
                wger_id=data["wger_id"],
                name=data["name"],
                description=data["description"],
                body_part=data["body_part"],
            )
        saved_exercises.append(exercise)

    return saved_exercises  #was giving an error and returned none when i was trying to fetcn
