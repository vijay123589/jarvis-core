import json
import os
from datetime import datetime

MEMORY_FILE = "memory.json"


def initialize():
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump(
                {
                    "user": {},
                    "history": []
                },
                f,
                indent=2
            )


def load():
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save(command):
    data = load()

    entry = {
        "command": command,
        "timestamp": datetime.now().isoformat()
    }

    data["history"].append(entry)

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)


def set_user(name):
    data = load()
    data["user"]["name"] = name
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_user():
    data = load()
    return data.get("user", {})
