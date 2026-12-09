import pygame
from errors import ParseError, MapError, PygameError
from parser import MapGen
from map import Map
from fly_in import fly_in
from visualizer import PygameMap
from menu import Menu


def main() -> None:
    chosen_map: Menu = Menu(1920, 1000)
    chosen_map.run()
    path = f"maps{chosen_map.map}.txt"
    try:
        pygame.init()
        mymap: Map = MapGen(path, chosen_map.map).parser()
        mymap.create_drones()
        simulation = fly_in(mymap.drones)
        visualizer: PygameMap = PygameMap(mymap, simulation, 1920, 1000)
        visualizer.run()
    except ParseError as e:
        print(f"{e}")
    except PygameError as e:
        print(f"{e}")
    except MapError as e:
        print(f"{e}")
    except ValueError as e:
        print(f"{e}")
    except FileNotFoundError as e:
        print(f"{e}")


if __name__ == "__main__":
    main()
