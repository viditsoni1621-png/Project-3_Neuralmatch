import json
import os


PROFILE_PATH = "profile.json"


# Save user profile
def save_profile(profile_data):

    with open(PROFILE_PATH, "w") as file:
        json.dump(profile_data, file)


# Load saved profile
def load_profile():

    if os.path.exists(PROFILE_PATH):

        with open(PROFILE_PATH, "r") as file:
            return json.load(file)

    return {}