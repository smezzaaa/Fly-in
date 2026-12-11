from hubs import Hub, EndHub, StartHub


class AStar:
    def __init__(self) -> None:
        pass

    def get_distance(self, a: Hub, b: Hub) -> int:
        ax = a.coord[0]
        bx = b.coord[0]
        ay = a.coord[1]
        by = b.coord[1]
        dst_x: int = abs(ax - bx)
        dst_y: int = abs(ay - by)
        return (dst_x + dst_y)

    def retrace_path(
            self,
            parents: dict[tuple[Hub, int], tuple[Hub, int] | None],
            end: tuple[Hub, int]) -> list[tuple[Hub, int]]:
        raw: list[tuple[Hub, int]] = []
        curr: tuple[Hub, int] | None = end
        while curr is not None:
            raw.append(curr)
            curr = parents[curr]
        raw.reverse()

        path: list[tuple[Hub, int]] = [raw[0]]
        for (prev_hub, prev_t), (hub, t) in zip(raw, raw[1:]):
            if hub.zone == "restricted" and hub is not prev_hub:
                hub.parent = prev_hub
                for mid_t in range(prev_t + 1, t):
                    path.append((hub, mid_t))
            path.append((hub, t))
        return path

    def calculate_t(self, n: Hub, curr_t: int, curr: Hub) -> int:
        if n.zone == "restricted" and curr is not n:
            return curr_t + 2
        else:
            return curr_t + 1

    def algorithm(self, start: StartHub,
                  end: EndHub) -> list[tuple[Hub, int]]:
        logged: list[tuple[Hub, int]] = []
        seen: set[tuple[Hub, int]] = set()
        g_costs: dict[tuple[Hub, int], int] = {(start, 0): 0}
        parents: dict[tuple[Hub, int], tuple[Hub, int] | None] = {
            (start, 0): None
        }
        logged.append((start, 0))
        start.h_cost = self.get_distance(start, end)

        while logged:
            curr = logged[0]
            for x in logged:
                x_cost = x[0].get_cost(g_costs, x[1])
                curr_cost = curr[0].get_cost(g_costs, curr[1])
                if (x_cost < curr_cost) or \
                        ((x_cost == curr_cost) and
                         (x[0].h_cost < curr[0].h_cost)):
                    curr = x
            logged.remove(curr)
            seen.add(curr)
            if (curr[0] == end):
                return self.retrace_path(parents, curr)
            neighbours = curr[0].n_hubs.copy()
            neighbours.add(curr[0])
            for n in neighbours:
                next_t = self.calculate_t(n, curr[1], curr[0])
                next_state = (n, next_t)
                if next_state in seen:
                    continue
                if n is not curr[0]:
                    connection = n.get_connection(curr[0])
                    if connection.is_full_at(curr[1] + 1):
                        continue
                if n.is_full_at(next_t):
                    continue
                move_cost = next_t - curr[1]
                temp_path = g_costs[curr] + move_cost
                previous_cost = g_costs.get(next_state, float("inf"))
                if temp_path < previous_cost:
                    g_costs[next_state] = temp_path
                    n.h_cost = self.get_distance(n, end)
                    parents[next_state] = curr
                    if next_state not in logged:
                        logged.append(next_state)
        return []
