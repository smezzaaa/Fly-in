import pygame
from errors import ParseError, MapError
from parser import MapGen
from map import Map
from fly_in import fly_in
from gui import PygameMap

def main():
    path = "/home/smeza-ro/Desktop/Fly-in/maps/challenger/01_the_impossible_dream.txt"
    try:
        pygame.init()
        mymap = MapGen(path).parser()
        mymap.create_drones()
        simulation = fly_in(mymap.drones)
        visualizer = PygameMap(mymap, simulation, 1920, 1000)
        visualizer.run()
    except ParseError as e:
        print(f"{e}")
    except MapError as e:
        print(f"{e}")
    except ValueError as e:
        print(f"{e}")
    except FileNotFoundError as e:
        print(f"{e}")


if __name__ == "__main__":
    main()