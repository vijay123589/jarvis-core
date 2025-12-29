from app.memory import last_command_with_time
from datetime import datetime, timedelta

def suggest_action():
    last = last_command_with_time()
    if not last:
        return None

    # Get last command time
    last_time = datetime.fromisoformat(last["timestamp"])
    now = datetime.now()

    # Example: if last action was >12 hours ago, suggest repeating
    if now - last_time > timedelta(hours=12):
        return f"It's been a while since your last action: '{last['command']}'. Do you want to repeat it?"
    return None
