import pygame
from errors import ParseError, MapError, PygameError
from parser import MapGen
from map import Map
from visualizer import PygameMap
from menu import Menu
from fly_in import Simulation

RED = "\033[31m"
RESET = "\033[0m"


def main() -> None:
    chosen_map: Menu = Menu(1920, 1000)
    chosen_map.run()
    if not chosen_map.map:
        return
    path = f"maps{chosen_map.map}.txt"
    try:
        pygame.init()
        mymap: Map = MapGen(path, chosen_map.map).parser()
        mymap.create_drones()
        simulation: Simulation = Simulation(mymap.drones)
        visualizer: PygameMap = PygameMap(mymap,
                                          simulation.fly_in(), 1920, 1000)
        visualizer.run()
    except ParseError as e:
        print(f"{RED}[ERROR] {e}{RESET}")
    except PygameError as e:
        print(f"{RED}[ERROR] {e}{RESET}")
    except MapError as e:
        print(f"{RED}[ERROR] {e}{RESET}")
    except ValueError as e:
        print(f"{RED}[ERROR] {e}{RESET}")
    except FileNotFoundError as e:
        print(f"{RED}[ERROR] {e}{RESET}")


if __name__ == "__main__":
    main()
