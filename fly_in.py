from drones import Drone
from hubs import Hub


class Simulation:
    def __init__(self, drones: list[Drone]) -> None:
        self.drones: list[Drone] = drones

    def simulation(self) -> dict[int, list[tuple[Drone, Hub]]]:
        timeline: dict[int, list[tuple[Drone, Hub]]] = {}

        for drone in self.drones:
            for hub, turn in drone.path:
                if turn not in timeline:
                    timeline[turn] = []
                timeline[turn].append((drone, hub))
        return timeline

    def fly_in(self) -> dict[int, list[tuple[Drone, Hub]]]:
        for d in self.drones:
            d.create_new_path()
            d.booking_hub()
        return self.simulation()
