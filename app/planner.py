def plan_task(command: str):
    """
    Breaks a command into structured steps.
    """
    return [
        {"step": 1, "action": "understand_command", "input": command},
        {"step": 2, "action": "decide_tools"},
        {"step": 3, "action": "prepare_execution"}
    ]
