import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.abspath(os.path.join(BASE_DIR, "..", "contacts.json"))


def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {"contacts": []}

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            # SAFETY CHECK
            if isinstance(data, list):
                return {"contacts": data}

            if "contacts" in data:
                return data

            return {"contacts": []}

    except (json.JSONDecodeError, FileNotFoundError):
        return {"contacts": []}


def save_contacts(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)