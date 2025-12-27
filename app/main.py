from planner import plan_task

def main():
    print("Jarvis Core v0.1")
    command = input("What should I do? > ")

    plan = plan_task(command)

    print("\nPlanned steps:")
    for step in plan:
        print(step)

if __name__ == "__main__":
    main()
