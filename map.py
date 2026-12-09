from connections import Connection
from hubs import Hub, EndHub, StartHub
from drones import Drone


class Map:
    def __init__(self,
                 name: str,
                 nb_drones: int,
                 start: StartHub,
                 end: EndHub,
                 hubs: list[Hub],
                 connections: list[Connection]):
        self.name: str = name
        self.nb_drones: int = nb_drones
        self.drones: list[Drone] = []
        self.start: StartHub = start
        self.end: EndHub = end
        self.hubs: list[Hub] = hubs
        self.connections: list[Connection] = connections

    def create_drones(self) -> None:
        for i in range(1, self.nb_drones + 1):
            self.drones.append(Drone(self.start, self.end, i, self.start))

    def initialize_hub_cost(self) -> None:
        for h in self.hubs:
            if h.zone == "priority":
                h.t_cost = 0.9
            if h.zone == "restricted":
                h.t_cost = 2.0
