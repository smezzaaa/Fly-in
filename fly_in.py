from errors import MapError
from hubs import Hub, StartHub, EndHub
from connections import Connection
from drones import Drone

def simulation(drones):
    timeline = {}

    for drone in drones:
        for hub, turn in drone.path:
            if turn not in timeline:
                timeline[turn] = []

            timeline[turn].append((drone, hub))

    return timeline

def fly_in(drones: Drone):
    for d in drones:
        d.create_new_path()
        #d.set_status()
        d.booking_hub()
    for drone in drones:
        print(drone.id, [(hub.name, turn) for hub, turn in drone.path])
    return simulation(drones)