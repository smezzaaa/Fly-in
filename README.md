*This project has been created as part of the 42 curriculum by smeza-ro.*

# Fly-In

## Description

Fly-In is a Python drone-routing simulation. Given a map of hubs and links, the program plans routes for a fleet of drones and displays their progress through the network. The goal is to move every drone from the start hub to the destination while respecting blocked areas, slow restricted areas, and per-turn capacity limits on hubs and links.

The interface lets you choose a difficulty and map, then step through the resulting simulation.

## Features

- Time-aware A* route search over hub-and-time states.
- Hub and connection capacity reservations to coordinate sequentially planned drones.
- Waiting in place when a hub or link is temporarily full.
- Zone behavior: blocked hubs cannot be traversed, restricted hubs take longer to cross, and priority hubs influence route ranking.
- A Pygame interface with colored hubs, labeled capacities, links, animated drone sprites, and turn-by-turn playback.

## Instructions

### Requirements

- Python 3.10 or newer.
- `pip` and `make`.
- Pygame. The Makefile's install target also installs Flake8 and mypy for code checks.

### Install and run

From the repository root, optionally create and activate a virtual environment, then install the project dependencies and launch the program:

```sh
python3 -m venv .venv
source .venv/bin/activate
make install
make run
```

There is no separate compilation step; this is a Python application. Alternatively, after installing Pygame, start it with `python3 main.py`.

In the window, choose a difficulty and then a map. Press the **Right Arrow** key to advance the simulation one turn at a time; close the window to exit.

Run the strict code checks with:

```sh
make lint-strict
```

## Algorithm and implementation strategy

### Map model

The parser reads a text map and builds a graph. Hubs are vertices with integer grid coordinates and optional metadata. Connections are edges between hubs and can also have capacity metadata. The map format requires the drone count first, followed by start/end/regular hub declarations and then connections. See the bundled files under `maps/` for complete examples.

### Route planning

The route planner uses A*-style search on states of the form `(hub, turn)`, rather than treating a hub alone as a state. This lets it distinguish arriving at the same hub at different times. It tracks candidate states, visited states, accumulated elapsed-time cost, and parent states so it can reconstruct a route. The heuristic is Manhattan distance between hub coordinates. The search score also includes the current hub's zone cost; priority hubs receive a slightly lower ranking cost.

A move to a normal or priority hub takes one turn. Entering a restricted hub takes two turns, represented in the route with an intermediate time state. Blocked hubs are excluded from connections. A drone may also remain at its current hub for a turn, which allows it to wait for capacity to become available.

### Fleet scheduling and capacities

Drones are planned one at a time. After a route is found, the program records the route's hub and link reservations by turn before planning the next drone. Later searches therefore avoid hub or link slots that have already reached capacity. This is a sequential scheduling strategy; it does not search all drones' routes jointly.

### Visualization

The Pygame view scales the map to fit the window and draws its connections and hubs. Hub colors and capacity labels make map constraints visible. Drone sprites move smoothly toward their next positions, while the turn counter and console log show the current step. Advancing with the Right Arrow keeps the playback under the user's control, making waits, restricted crossings, and traffic constraints easier to follow.

## Example input and expected output

The bundled `maps/easy/01_linear_path.txt` map has two drones and one route through two intermediate hubs:

```text
nb_drones: 2

start_hub: start 0 0 [color=green]
hub: waypoint1 1 0 [color=blue]
hub: waypoint2 2 0 [color=blue]
end_hub: goal 3 0 [color=red]

connection: start-waypoint1
connection: waypoint1-waypoint2
connection: waypoint2-goal
```

Choose **Easy** and then **01_linear_path**. The first drone takes the direct route. Because the intermediate hubs and links have capacity one per turn, the second drone waits at the start for one turn. Pressing the Right Arrow produces this movement log (ANSI colors omitted):

```text
=== TURN 1 ===
<D1>-<waypoint1> <D2>-<start>
=== TURN 2 ===
<D1>-<waypoint2> <D2>-<waypoint1>
=== TURN 3 ===
<D1>-<goal> <D2>-<waypoint2>
=== TURN 4 ===
<D2>-<goal>
```

## Resources

- [Python 3 documentation](https://docs.python.org/3/)
- [Pygame documentation](https://www.pygame.org/docs/)
- [Introduction to the A* algorithm — Red Blob Games](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
- [Bundled map catalogue and challenge notes](maps/README.md)

### Use of AI

AI assistance was used to inspect the existing implementation and prepare this documentation, including the algorithm, map format, run instructions, and example walkthrough. In the preceding code-maintenance task, AI also added explicit generic type parameters to existing annotations in `hubs.py`, `a_star.py`, `drones.py`, `fly_in.py`, `parser.py`, `visualizer.py`, and `menu.py` to satisfy strict mypy checks. Those annotation changes did not alter route-planning or simulation behavior. No AI-generated map data, sprite artwork, or route-planning logic is being claimed here.
