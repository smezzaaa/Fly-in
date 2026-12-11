import pygame
from pygame import Rect, Surface
from typing import Any

MAP_LEVEL = {
            "easy",
            "medium",
            "hard",
            "challenger"}


class Button:
    def __init__(self, name: str, x: float, y: float):
        self.name: str = name
        self.x: float = x
        self.y: float = y
        self.color: str = "midnightblue"
        self.shape: Rect = pygame.Rect(x, y, 640, 75)
        if name == "01_the_impossible_dream":
            self.font: pygame.font.Font = pygame.font.SysFont("impact", 60)
        else:
            self.font = pygame.font.SysFont("impact", 70)

    def draw_button(self, screen: Surface,
                    mouse_pos: tuple[int, int]) -> None:
        if self.shape.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (0, 255, 255), self.shape)
        pygame.draw.rect(screen, self.color, self.shape, 5)
        cap_name = self.name.upper()
        label = self.font.render(f"{cap_name}", False, (25, 25, 112))
        screen.blit(label, (self.x + 10, self.y + 18))


class Menu:
    def __init__(self, width: int, height: int):
        self.width: int = width
        self.height: int = height
        self.running: bool = True
        self.map: str = ""
        self.screen: Any = None
        self.status: str = "HOME"
        self.buttons: list[Button] = []
        self.labels: list[str] = ["easy", "medium", "hard", "challenger"]
        self.menu_font: Any = None

    def run(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        clock = pygame.time.Clock()
        self.prepare_layout()
        while self.running:
            self.handle_events()
            self.draw()
            clock.tick(60)

    def prepare_layout(self) -> None:
        i = 0
        self.menu_font = pygame.font.SysFont("impact", 100, True)
        for x in self.labels:
            new_button = Button(x, (self.width / 3), (self.height / 3) + i)
            self.buttons.append(new_button)
            i += 88

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or self.status == "DONE":
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.update(event.pos)

    def update(self, pos: tuple[int, int]) -> None:
        for b in self.buttons:
            if b.shape.collidepoint(pos):
                self.map += f"/{b.name}"
                if self.status == "HOME":
                    self.status = "MAP_SELECTION"
                elif self.status == "MAP_SELECTION":
                    self.status = "DONE"
                self.set_labels(b.name)
                self.buttons.clear()
                self.prepare_layout()
                break

    def draw(self) -> None:
        if self.status == "HOME":
            self.screen.fill("gold")
            title = self.menu_font.render("FLY-IN GAME:"
                                          " choose your level",
                                          True, (25, 25, 112))
            self.screen.blit(title, (450, 150))
        elif self.status == "MAP_SELECTION":
            self.screen.fill("magenta")
            title = self.menu_font.render("FLY-IN GAME:"
                                          " choose your map",
                                          True, (25, 25, 112))
            self.screen.blit(title, (450, 150))
        for b in self.buttons:
            mouse_pos = pygame.mouse.get_pos()
            b.draw_button(self.screen, mouse_pos)
        pygame.display.flip()

    def set_labels(self, level: str) -> None:
        self.labels.clear()
        if level == "easy":
            self.labels = ["01_linear_path",
                           "02_simple_fork",
                           "03_basic_capacity"]
        elif level == "medium":
            self.labels = ["01_dead_end_trap",
                           "02_circular_loop",
                           "03_priority_puzzle"]
        elif level == "hard":
            self.labels = ["01_maze_nightmare",
                           "02_capacity_hell",
                           "03_ultimate_challenge"]
        elif level == "challenger":
            self.labels = ["01_the_impossible_dream"]
