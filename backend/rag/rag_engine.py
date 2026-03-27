def interpret_command(command):
    command = command.lower()
    action = {}

    if "red" in command:
        action["color"] = "red"
    elif "blue" in command:
        action["color"] = "blue"
    elif "green" in command:
        action["color"] = "green"

    if "bright" in command:
        action["brightness"] = "increase"
    elif "dark" in command:
        action["brightness"] = "decrease"

    if "rotate" in command:
        action["transform"] = "rotate"

    return action