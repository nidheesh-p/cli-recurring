class CommandError(Exception):
    # Base generic error class for any command errors
    def __init__(self, message, code=1) -> None:
        super().__init__(message)
        self.code = code


class InvalidCommandError(CommandError):
    def __init__(self, message="Invalid command") -> None:
        super().__init__(message, code=2)


class InvalidParameterError(CommandError):
    def __init__(self, message="Invalid parameters") -> None:
        super().__init__(message, code=3)


class MissingParameterError(CommandError):
    def __init__(self, message="Missing parameters") -> None:
        super().__init__(message, code=4)
