from utils.constant import COMMANDS, COMMANDS_ADD, COMMANDS_DONATE
from utils.error_definition import InvalidCommandError
from command_handler import handle_add, handle_donate


def process_commands(lines):
    donors = {}
    campaigns = {}

    for line in lines:
        # Sanitise the input
        line = line.strip()
        if not line:
            continue

        # Retrieve parameters
        params = line.split()
        param_len = len(params)

        # Parameters should be atleast 2 to process the line
        if param_len < 2:
            raise InvalidCommandError(
                "Invalid input. Please add all the parameters")

        cmd = params[0]

        if cmd not in COMMANDS:
            raise InvalidCommandError(f"Unknown Command: {cmd}")

        if cmd == COMMANDS_ADD:
            handle_add(params, donors, campaigns)
        elif cmd == COMMANDS_DONATE:
            handle_donate(params, donors, campaigns)
    return donors, campaigns
