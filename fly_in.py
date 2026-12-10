from drones import Drone
from typing import Any


class Simulation:
    def __init__(self, drones: list[Drone]) -> None:
        self.drones: list[Drone] = drones

    def simulation(self) -> dict[int, Any]:
        timeline: dict[int, Any] = {}

        for drone in self.drones:
            for hub, turn in drone.path:
                if turn not in timeline:
                    timeline[turn] = []
                timeline[turn].append((drone, hub))
        return timeline

    def fly_in(self) -> dict[int, tuple]:
        for d in self.drones:
            d.create_new_path()
            d.booking_hub()
        return self.simulation()
