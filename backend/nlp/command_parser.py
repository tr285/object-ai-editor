def parse_command(command):
    command = command.lower()

    if "red" in command:
        return {"color": "red"}
    elif "blue" in command:
        return {"color": "blue"}
    elif "green" in command:
        return {"color": "green"}

    return {}