import pygame
from errors import PygameError

MAP_LEVEL = {"easy", "medium", "hard", "challenger"}

class Button:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.color = "blue"
        self.shape = pygame.Rect(x, y, 360, 68)
        self.font = pygame.font.SysFont(None, 30)

    def draw_button(self, screen):
        pygame.draw.rect(screen, self.color, self.shape)
        cap_name = self.name.upper()
        label = self.font.render(f"{cap_name}", True, (255, 255, 255))
        screen.blit(label, (self.x + 60, self.y + 20))


class Menu:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.running = True
        self.map = ""
        self.screen = None
        self.status = "HOME"
        self.buttons = []
        self.labels = ["easy", "medium", "hard", "challenger"]

    def run(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        clock = pygame.time.Clock()
        self.prepare_layout()
        while self.running:
            self.handle_events()
            self.draw()
            clock.tick(60)

    def prepare_layout(self):
        i = 0
        for l in self.labels:
            new_button = Button(l, (self.width / 3), (self.height / 3) + i)
            self.buttons.append(new_button)
            i += 88

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or self.status == "DONE":
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.update(event.pos)

    def update(self, pos):
        for b in self.buttons:
            if b.shape.collidepoint(pos):
                self.map += f"/{b.name}"
                if self.status == "HOME":
                    self.status = "SELECTION"
                elif self.status == "SELECTION":
                    self.status = "DONE"
                self.set_labels(b.name)
                self.buttons.clear()
                self.prepare_layout()
                break

    def draw(self):
        self.screen.fill("cyan")
        for b in self.buttons:
            b.draw_button(self.screen)
        pygame.display.flip()

    def set_labels(self, name):
        if name == "easy":
            self.labels = ["01_linear_path",
                           "02_simple_fork",
                           "03_basic_capacity"]
        elif name == "medium":
            self.labels = ["01_dead_end_trap",
                            "02_circular_loop",
                            "03_priority_puzzle"]
        elif name == "hard":
            self.labels = ["01_maze_nightmare",
                            "02_capacity_hell",
                            "03_ultimate_challenge"]
        elif name == "challenger":
            self.labels = ["01_the_impossible_dream"]