from voice import listen
from planner import plan_task
from actions import execute

def main():
    print("Jarvis Core v0.4 (Voice + Actions)")

    command = listen()
    print("You said:", command)

    plan = plan_task(command)

    for step in plan:
        action = step.get("action")
        input_text = step.get("input", "")
        execute(action, input_text)

if __name__ == "__main__":
    main()
