from app.actions import *

def plan(command):

    if "open vscode" in command:
        open_vscode()

    elif "open browser" in command:
        open_browser()

    elif "open youtube" in command:
        open_youtube()

    elif "open leetcode" in command:
        open_leetcode()

    elif command.startswith("search leetcode"):
        search_leetcode(command.replace("search leetcode", "").strip())

    elif command.startswith("search"):
        search_google(command.replace("search", "").strip())

    elif command.startswith("type"):
        type_text(command.replace("type", "").strip())

    elif command.startswith("create file"):
        create_file(command.replace("create file", "").strip())

    elif "save file" in command:
        press_ctrl_s()

    else:
        unknown()
