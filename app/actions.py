import os
import webbrowser
import subprocess
import sys

def execute(action: str, input_text: str = ""):
    action = action.lower()

    if action == "open_vs_code":
        open_vs_code()

    elif action == "open_browser":
        open_browser()

    elif action == "create_folder":
        create_folder(input_text)

    else:
        print(f"[!] Unknown action: {action}")

def open_vs_code():
    print("[ACTION] Opening VS Code...")
    try:
        path = r"C:\Users\vijay\AppData\Local\Programs\Microsoft VS Code\Code.exe"
        subprocess.Popen([path])
    except FileNotFoundError:
        print("VS Code not found at the specified path.")


def open_browser():
    print("[ACTION] Opening browser...")
    webbrowser.open("https://www.google.com")

def create_folder(name: str):
    if not name:
        print("No folder name provided.")
        return
    print(f"[ACTION] Creating folder: {name}")
    os.makedirs(name, exist_ok=True)
