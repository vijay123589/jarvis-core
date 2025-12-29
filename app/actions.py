import os
import time
import webbrowser
import subprocess
import pyautogui
from app.speak import speak

def open_vscode():
    os.system("code")
    speak("VS Code opened")

def open_browser():
    webbrowser.open("https://www.google.com")
    speak("Browser opened")

def open_youtube():
    webbrowser.open("https://youtube.com")
    speak("YouTube opened")

def open_leetcode():
    webbrowser.open("https://leetcode.com/problemset/all/")
    speak("LeetCode opened")

def search_google(query):
    webbrowser.open(
        "https://www.google.com/search?q=" + query.replace(" ", "+")
    )
    speak("Searching Google")

def search_leetcode(problem):
    webbrowser.open(
        "https://leetcode.com/problemset/all/?search=" +
        problem.replace(" ", "%20")
    )
    speak("Searching LeetCode")

def create_file(path):
    with open(path, "w") as f:
        f.write("")
    speak("File created")

def write_file(path, text):
    with open(path, "a") as f:
        f.write(text + "\n")
    speak("Written to file")

def type_text(text):
    time.sleep(1)
    pyautogui.write(text, interval=0.05)
    speak("Typed")

def press_enter():
    pyautogui.press("enter")

def press_ctrl_s():
    pyautogui.hotkey("ctrl", "s")

def run_command(cmd):
    subprocess.Popen(cmd, shell=True)
    speak("Command executed")

def unknown():
    speak("Command not implemented")
