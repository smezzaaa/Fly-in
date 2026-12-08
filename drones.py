from a_star import a_star
from errors import MapError

class Drone():
    def __init__(self, start, goal, id, pos):
        self.start = start
        self.goal = goal
        self.id = id
        self.pos = pos
        self.path = []
        self.r_count = 0
        self.landed = False

    def booking_hub(self):
        for i, (curr, t) in enumerate(self.path):
            if i > 0:
                previous_hub = self.path[i - 1][0]
                if previous_hub is not curr:
                    curr.get_connection(previous_hub).book(t)

            if curr is not self.start and curr is not self.goal:
                curr.book(t)

    def create_new_path(self):
        self.path = a_star(self.start, self.goal, self)
        if not self.path:
            raise MapError("no path has been found")
        #print(f"=== DRONE {self.id} ===")
        #for ht in self.path:
        #    print(f"in {ht[0].name} at turn {ht[1]}") # memo: in a_star {hub:turn} in status {turn:hub}

    def move_to(self, hub, t):
        self.status[t] = hub

    def has_landed(self):
        if self.pos == self.goal:
            return True
        return False