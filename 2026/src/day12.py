"""
Advent of Code 2026 - Day 12
https://adventofcode.com/2026/day/12
"""

import sys
import heapq

from collections.abc import Callable, Iterable

SIDES = ("L", "R", "U", "D")
STEPS = ((0, 1), (0, -1), (1, 0), (-1, 0))

Grid = list[str]
RoomMap = list[list[str]]
Doors = dict[str, tuple[int, int]]
DistMatrix = dict[str, dict[str, float]]
Node = tuple[int, ...]


def parser(fp: str) -> dict[str, list[RoomMap | Grid]]:
    """
    Parses the input
    """

    with open(fp, encoding="utf-8") as f:
        lines = [line.strip() for line in f]

    rooms = {}
    room_name = None
    room = []

    for line in lines:
        if line.startswith("Room"):
            room_name = line[6]
            rooms[room_name] = []

        elif not line:
            if room:
                rooms[room_name].append(room)
                room = []

        else:
            room.append(line)

    if room:
        rooms[room_name].append(room)

    return rooms


def get_doors(grid: Grid) -> Doors:
    """
    Return the (row, col) of the opening on each side of a mundane room.
    """

    n = len(grid)

    return {
        "L": next((i, 0) for i in range(n) if grid[i][0] == "."),
        "R": next((i, n - 1) for i in range(n) if grid[i][-1] == "."),
        "U": next((0, j) for j in range(n) if grid[0][j] == "."),
        "D": next((n - 1, j) for j in range(n) if grid[-1][j] == "."),
    }


def dijkstra(
    start: Node,
    neighbours: Callable[[Node], Iterable[tuple[Node, int | float]]],
) -> dict[Node, int | float]:
    """
    Shortest distances from start; neighbours(node) yields (node, weight).
    """

    dist = {start: 0}
    queue = [(0, start)]

    while queue:
        d, node = heapq.heappop(queue)

        if d != dist[node]:
            continue

        for nxt, weight in neighbours(node):
            nd = d + weight

            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                heapq.heappush(queue, (nd, nxt))

    return dist


def door_matrix(
    doors: dict[str, Node],
    neighbours: Callable[[Node], Iterable[tuple[Node, int | float]]],
) -> DistMatrix:
    """
    Distance from every door to every other door.
    """

    result = {}

    for start_side, start in doors.items():
        dist = dijkstra(start, neighbours)
        result[start_side] = {
            side: dist.get(door, float("inf"))
            for side, door in doors.items()
        }

    return result


def mundane_distances(grid: Grid) -> DistMatrix:
    """
    Shortest distances between the four doors of a mundane room.
    """
    n = len(grid)

    def neighbours(cell):
        i, j = cell
        for di, dj in STEPS:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n and grid[a][b] == ".":
                yield (a, b), 1

    return door_matrix(get_doors(grid), neighbours)


def build_graph(
    room_map: RoomMap,
    distances: dict[str, DistMatrix],
) -> dict[tuple[int, int, str], list[tuple[tuple[int, int, str],
                                           int | float]]]:
    """
    Graph of doorway nodes (i, j, side) for a map of child rooms.
    """

    n = len(room_map)
    graph = {}

    for i in range(n):
        for j in range(n):
            room = room_map[i][j]

            for a in SIDES:
                graph[(i, j, a)] = [
                    ((i, j, b), distances[room][a][b]) for b in SIDES
                ]

    for i in range(n):
        for j in range(n):
            if j + 1 < n:
                graph[(i, j, "R")].append(((i, j + 1, "L"), 1))
                graph[(i, j + 1, "L")].append(((i, j, "R"), 1))

            if i + 1 < n:
                graph[(i, j, "D")].append(((i + 1, j, "U"), 1))
                graph[(i + 1, j, "U")].append(((i, j, "D"), 1))

    return graph


def recursive_distances(
    room_map: RoomMap,
    distances: dict[str, DistMatrix],
) -> DistMatrix:
    """
    Compress a room map into distances between its four external doors.
    """
    n = len(room_map)
    graph = build_graph(room_map, distances)

    doors = {
        "L": (n // 2, 0, "L"),
        "R": (n // 2, n - 1, "R"),
        "U": (0, n // 2, "U"),
        "D": (n - 1, n // 2, "D"),
    }

    return door_matrix(doors, lambda node: graph[node])


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    rooms = parser(fp)

    distances = {
        name: mundane_distances(maps[1])
        for name, maps in rooms.items()
    }

    for _ in range(9):
        distances = {
            name: recursive_distances(maps[0], distances)
            for name, maps in rooms.items()
        }

    return distances["T"]["L"]["R"]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")
