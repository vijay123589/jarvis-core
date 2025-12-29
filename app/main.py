from app.voice import listen
from app.speak import speak
from app.planner import plan
from app.memory import save, initialize
from app.config import WAKE_WORD, STOP_WORDS, SLEEP_WORDS

def main():
    initialize()
    speak("Jarvis online")
    active = False

    while True:
        command = listen()
        if not command:
            continue

        if any(w in command for w in STOP_WORDS):
            speak("Shutting down")
            break

        if any(w in command for w in SLEEP_WORDS):
            active = False
            speak("Sleeping")
            continue

        if WAKE_WORD in command:
            active = True
            speak("Yes")
            continue

        if not active:
            continue

        save(command)
        plan(command)

if __name__ == "__main__":
    main()
