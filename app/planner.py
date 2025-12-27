def plan_task(command: str):
    command = command.lower()

    if "vs code" in command or "vscode" in command:
        return [{"action": "open_vs_code"}]

    if "browser" in command or "google" in command:
        return [{"action": "open_browser"}]

    if "create folder" in command:
        name = command.replace("create folder", "").strip()
        return [{"action": "create_folder", "input": name}]

    return [
        {"action": "understand_command", "input": command},
        {"action": "decide_tools"},
        {"action": "prepare_execution"}
    ]
