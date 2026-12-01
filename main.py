
import pygame
from fly_in import ParseError, MapGen, Map, MapError, fly_in, Drone
from gui import PygameMap

#pygame.init()
#screen = pygame.display.set_mode((800, 600))
#running = True
#while running:
#	for event in pygame.event.get():
#		if event.type == pygame.QUIT:
#			running = False

def main():
    path = "/home/smeza-ro/Desktop/Fly-in/maps/medium/01_dead_end_trap.txt"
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