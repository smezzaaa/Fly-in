from drones import Drone
from typing import Any


def simulation(drones: list[Drone]) -> dict[int, Any]:
    timeline: dict[int, Any] = {}

    for drone in drones:
        for hub, turn in drone.path:
            if turn not in timeline:
                timeline[turn] = []
            timeline[turn].append((drone, hub))
    return timeline


def fly_in(drones: list[Drone]) -> dict[int, tuple]:
    for d in drones:
        d.create_new_path()
        d.booking_hub()
    return simulation(drones)
