class CommandError(Exception):
    pass

def parse_command(text):
    parts = text.strip().split()
    if not parts:
        raise CommandError("No command provided")

    action = parts[0]
    args = parts[1:]

    if action == "onboard_user":
        if len(args) != 2:
            raise CommandError("Usage: onboard_user <username> <role>")
        return {"action": action, "username": args[0], "role": args[1]}

    if action == "reset_password":
        if len(args) != 1:
            raise CommandError("Usage: reset_password <username>")
        return {"action": action, "username": args[0]}
    
    if action == "delete_user":
        if len(args) != 1:
            raise CommandError("Usage: delete <username>")
        return {"action": action, "username": args[0]}

    raise CommandError(f"Unknown command: {action}")
