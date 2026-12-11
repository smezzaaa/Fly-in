from map import Map
from drones import Drone
from errors import PygameError
import pygame
from typing import Any
import math
from pygame import Rect

GREEN = "\033[32m"
RESET = "\033[0m"


class NyanCat(pygame.sprite.Sprite):
    def __init__(self, image: Any, coord: tuple[float, float]):
        super().__init__()
        self.image: Any = image
        self.coord: tuple[float, float] = coord
        self.turn: int = 0
        self.rect: Rect = self.image.get_rect()
        self.rect.center = (int(coord[0]), int(coord[1]))
        self.target: tuple[float, float] = (coord[0], coord[1])

    def set_target(self, pos: tuple[float, float]) -> None:
        self.target = (float(pos[0]), float(pos[1]))

    def update_cat(self, speed: float) -> None:
        dx = self.target[0] - self.coord[0]
        dy = self.target[1] - self.coord[1]
        distance = math.hypot(dx, dy)
        if distance > speed:
            self.coord = (
                self.coord[0] + dx / distance * speed,
                self.coord[1] + dy / distance * speed,
            )
        else:
            self.coord = self.target
        self.rect.center = (int(self.coord[0]), int(self.coord[1]))


class PygameMap:
    def __init__(self, game_map: Map, simulation: dict[int, Any],
                 width: int, height: int):
        self.game_map: Map = game_map
        self.simulation: dict[int, Any] = simulation
        self.width: int = width
        self.height: int = height
        self.running: bool = True
        self.turn: int = 0
        self.turn_label: Any = None
        self.screen: Any = None
        self.font: pygame.font.Font = pygame.font.SysFont("impact", 24)
        self.cat: pygame.sprite.Group[NyanCat] = pygame.sprite.Group()
        self.cat_drone: dict[Drone, NyanCat] = {}
        self.scale: float = 0.0
        self.offset_x: float = 0.0
        self.offset_y: float = 0.0
        self.max_x: float = 0.0
        self.min_y: float = 0.0
        self.to_print: str = ""

    def set_drone(self) -> None:
        for d in self.game_map.drones:
            scaled_coord = self.to_screen(self.game_map.start.coord)
            if self.game_map.name == "/challenger/01_the_impossible_dream":
                one_cat = NyanCat(pygame.image.load("momo_drone.png"),
                                  scaled_coord)
            else:
                one_cat = NyanCat(pygame.image.load("nyancat_drone.png"),
                                  scaled_coord)
            self.cat.add(one_cat)
            self.cat_drone[d] = one_cat

    def run(self) -> None:
        self.screen = pygame.display.set_mode((self.width, self.height))
        clock = pygame.time.Clock()
        self.prepare_layout()
        while self.running:
            self.handle_events()
            for d, cat in self.cat_drone.items():
                cat.update_cat(20)
            self.draw()
            clock.tick(60)

    def prepare_layout(self) -> None:
        hubs = self.game_map.hubs
        if self.width <= 160 or self.height <= 160:
            raise PygameError("Window is too small for the map margins")
        xs = [hub.coord[0] for hub in hubs]
        ys = [hub.coord[1] for hub in hubs]
        self.min_x, self.max_x = min(xs), max(xs)
        self.min_y, self.max_y = min(ys), max(ys)
        map_width = max(self.max_x - self.min_x, 1)
        map_height = max(self.max_y - self.min_y, 1)
        available_width = self.width - 2 * 160
        available_height = self.height - 2 * 160
        self.scale = min(
            available_width / map_width,
            available_height / map_height,
        )
        drawn_width = (self.max_x - self.min_x) * self.scale
        drawn_height = (self.max_y - self.min_y) * self.scale
        self.offset_x = (self.width - drawn_width) / 2
        self.offset_y = (self.height - drawn_height) / 2
        self.set_drone()

    def to_screen(self, coord: tuple[int, int]) -> tuple[int, int]:
        x, y = coord
        screen_x = self.offset_x + (x - self.min_x) * self.scale
        if self.game_map.name == "/challenger/01_the_impossible_dream":
            screen_y = self.offset_y + (self.max_y - y) * 100
        else:
            screen_y = self.offset_y + (self.max_y - y) * self.scale
        return round(screen_x), round(screen_y)

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.update()

    def update(self) -> None:
        if self.all_landed():
            return
        current_turn = self.turn + 1
        print(f"{GREEN}=== TURN {current_turn} ==={RESET}")
        moves: list[tuple[Drone, Any]] = self.simulation.get(current_turn, [])
        for d, h in moves:
            if h.zone == "restricted" and d.r_count == 0:
                conn = h.get_connection(h.parent)
                self.to_print += f"<D{d.id}>-"f"<{conn.a.name}-{conn.b.name}> "
                dx = (self.to_screen(h.coord)[0]
                      - self.cat_drone[d].coord[0]) / 2
                dy = (self.to_screen(h.coord)[1]
                      - self.cat_drone[d].coord[1]) / 2
                self.cat_drone[d].set_target(
                                            (dx + self.cat_drone[d].coord[0],
                                             dy + self.cat_drone[d].coord[1]))
                d.r_count += 1
            else:
                self.to_print += f"{GREEN}<D{d.id}>-<{h.name}>{RESET} "
                self.cat_drone[d].set_target(self.to_screen(h.coord))
                d.r_count = 0
            if h is self.game_map.end:
                d.landed = True
        self.to_print.strip()
        print(f"{GREEN}{self.to_print}{RESET}")
        self.to_print = ""
        self.turn = current_turn

    def draw(self) -> None:
        self.screen.fill((25, 30, 40))
        self.turn_label = self.font.render(f"TURN : {self.turn}",
                                           False, (255, 255, 255))
        self.screen.blit(self.turn_label, (1500, 900))
        for c in self.game_map.connections:
            a = self.to_screen(c.a.coord)
            b = self.to_screen(c.b.coord)
            pygame.draw.line(self.screen, (120, 130, 145), a, b, 4)
        for h in self.game_map.hubs:
            pos = self.to_screen(h.coord)
            if h.color == "rainbow":
                h.color = "white"
            pygame.draw.circle(self.screen, h.color, pos, 22)
            if h is self.game_map.start or h is self.game_map.end:
                label = self.font.render(f"{h.name} - {h.max_c}",
                                         True, (255, 255, 255))
            else:
                label = self.font.render(f"{h.name} - {int(h.max_c)}",
                                         True, (255, 255, 255))
            self.screen.blit(label, (pos[0] - 25, pos[1] + 28))
        self.cat.draw(self.screen)
        pygame.display.flip()

    def all_landed(self) -> bool:
        for d in self.game_map.drones:
            if not d.landed:
                return False
        return True
