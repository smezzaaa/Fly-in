

class ParseError(Exception):
    def __init__(self, msg: str):
        super().__init__(f"<ParseError> {msg}!")
        self.msg: str = msg


class MapError(Exception):
    def __init__(self, msg: str):
        super().__init__(f"<MapError> {msg}!")
        self.msg: str = msg


class PygameError(Exception):
    def __init__(self, msg: str):
        super().__init__(f"<PygameError> {msg}!")
        self.msg: str = msg
