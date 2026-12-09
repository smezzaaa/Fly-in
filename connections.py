from errors import ParseError
from hubs import Hub
from typing import Any


class Connection:
    def __init__(self, a: Hub, b: Hub, data=None):
        self.a: Hub = a
        self.b: Hub = b
        self.max_c: int = 1
        self.status: dict[int, int] = {}
        self.data: Any = data or []

    def check_data(self, msg: str):
        if not self.data:
            return
        if len(self.data) > 1:
            raise ParseError(f"{msg} extra keys in metadata:"
                             " expected one <max_link_capacity>")
        x = self.data[0]
        if x[0] != "max_link_capacity":
            raise ParseError(f"{msg} unknown key in metadata:"
                             " expected <max_link_capacity>")
        try:
            cap = int(x[1])
        except ValueError as e:
            raise ValueError(f"{msg} : {e}")
        if cap <= 0:
            raise ParseError(f"{msg} invalid metadata value:"
                             " expected positive int for <max_link_capacity>")

    def extract_data(self):
        if not self.data:
            return
        x = self.data[0]
        self.max_c = int(x[1])

    def is_full_at(self, t: int):
        return self.status.get(t, 0) >= self.max_c

    def book(self, t: int):
        self.status[t] = self.status.get(t, 0) + 1
