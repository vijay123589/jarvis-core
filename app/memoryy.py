import json
from datetime import datetime

FILE = "memory.json"

INITIAL_MEMORY = [
    {"time": "system", "fact": "User name is Vijay"},
    {"time": "system", "fact": "User is an engineering student"},
    {"time": "system", "fact": "User is building a Jarvis-like assistant"},
    {"time": "system", "fact": "User uses Windows and Python"}
]

def initialize():
    try:
        with open(FILE, "r"):
            return
    except:
        with open(FILE, "w") as f:
            json.dump(INITIAL_MEMORY, f, indent=2)

def save(command):
    with open(FILE, "r") as f:
        data = json.load(f)

    data.append({
        "time": datetime.now().isoformat(),
        "command": command
    })

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)
