from a_star import AStar
from errors import MapError
from hubs import Hub, StartHub, EndHub


class Drone():
    def __init__(self, start: StartHub, goal: EndHub, id: int, pos: Hub):
        self.start: StartHub = start
        self.goal: EndHub = goal
        self.id: int = id
        self.pos: Hub = pos
        self.path: list[tuple[Hub, int]] = []
        self.r_count: int = 0
        self.landed: bool = False

    def booking_hub(self) -> None:
        for i, (curr, t) in enumerate(self.path):
            if i > 0:
                previous_hub = self.path[i - 1][0]
                if previous_hub is not curr:
                    curr.get_connection(previous_hub).book(t)

            if curr is not self.start and curr is not self.goal:
                curr.book(t)

    def create_new_path(self) -> None:
        a_star: AStar = AStar()
        self.path = a_star.algorithm(self.start, self.goal)
        if not self.path:
            raise MapError("no path has been found")

    def has_landed(self) -> bool:
        if self.pos == self.goal:
            return True
        return False
