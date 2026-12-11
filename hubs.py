from errors import ParseError, MapError
from typing import Any

HUB_KEYS = {
            "zone",
            "color",
            "max_drones"}

ZONE_KEYS = {
            "normal",
            "blocked",
            "restricted",
            "priority"}


class Hub:
    def __init__(self, name: str, coord: tuple[int, int],
                 data: list[list[str]] | None = None):
        self.name: str = name
        self.coord: tuple[int, int] = coord
        self.color: str = "cyan"
        self.zone: str = "normal"
        self.max_c: float = 1.0
        self.data: Any = data or []
        self.connection: set[Any] = set()
        self.n_hubs: set[Hub] = set()
        self.t_cost: float = 1.0
        self.h_cost: float = float("inf")
        self.g_cost: float = 0.0
        self.blocked: bool = False
        self.parent: Any = None
        self.status: dict[int, int] = {}

    def validate_metadata(self, msg: str,
                          unlimited_capacity: bool = False) -> None:
        seen = set()
        for key, value in self.data:
            if key in seen:
                raise ParseError(f"{msg}: duplicated metadata key")
            if key not in HUB_KEYS:
                raise ParseError(f"{msg}: unknown metadata key")
            seen.add(key)
            if key == "zone" and value not in ZONE_KEYS:
                raise ParseError(f"{msg}: invalid zone type")
            elif key == "color" and not value.isalpha():
                raise ParseError(f"{msg}: invalid color type")
            if key == "max_drones" and not unlimited_capacity:
                try:
                    capacity = int(value)
                except ValueError as error:
                    raise ParseError(
                        f"{msg}: max_drones must be a positive integer"
                    ) from error
                if capacity <= 0:
                    raise ParseError(f"{msg}: max_drones"
                                     " must be a positive integer")

    def extract_metadata(self, unlimited_capacity: bool = False) -> None:
        for key, value in self.data:
            if key == "zone":
                self.zone = value
                if self.zone == "blocked":
                    self.blocked = True
            elif key == "color":
                self.color = value
            elif key == "max_drones" and not unlimited_capacity:
                self.max_c = int(value)

    def connect_to(self, msg: str, n: "Hub", connection: Any) -> None:
        if self.name == n.name:
            raise ParseError(f"{msg} invalid connection:"
                             " expected 2 different names")
        if self.blocked or n.blocked:
            return
        self.n_hubs.add(n)
        self.connection.add(connection)
        n.n_hubs.add(self)
        n.connection.add(connection)

    def is_full_at(self, t: int) -> bool:
        return self.status.get(t, 0) >= self.max_c

    def book(self, t: int) -> None:
        self.status[t] = self.status.get(t, 0) + 1

    def get_connection(self, neighbour: "Hub") -> Any:
        for c in self.connection:
            if c.a == neighbour or c.b == neighbour:
                return c
        raise MapError(f" connection <{self.name}-{neighbour.name}> not found")
        return None

    def get_cost(self, g_costs: dict[tuple["Hub", int], int],
                 t: int) -> float:
        self.g_cost = g_costs[(self, t)]
        return self.g_cost + self.h_cost + self.t_cost

    def get_neighbour(self) -> set["Hub"]:
        return self.n_hubs.copy()


class StartHub(Hub):
    def __init__(self, name: str, coord: tuple[int, int],
                 data: list[list[str]] | None = None):
        super().__init__(name, coord, data)
        self.max_c: float = float("inf")

    def check_data(self, msg: str) -> None:
        self.validate_metadata(msg, unlimited_capacity=True)

    def extract_data(self) -> None:
        self.extract_metadata(unlimited_capacity=True)


class EndHub(Hub):
    def __init__(self, name: str, coord: tuple[int, int],
                 data: list[list[str]] | None = None):
        super().__init__(name, coord, data)
        self.max_c: float = float("inf")

    def check_data(self, msg: str) -> None:
        self.validate_metadata(msg, unlimited_capacity=True)

    def extract_data(self) -> None:
        self.extract_metadata(unlimited_capacity=True)
