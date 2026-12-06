"""
Advent of Code 2026 - Day 6
https://adventofcode.com/2026/day/6
"""

import sys
from collections import deque
from itertools import combinations
import numpy as np


def parser(fp: str) -> dict[int, set[int]]:
    """
    Parses the input
    """

    with open(fp, 'r', encoding="utf-8") as f:
        lines = f.readlines()

    lines = [x.strip().split('-') for x in lines]
    lines = [(int(e[0]), list(map(int, e[1].split(',')))) for e in lines]

    adj = {}
    for src, dests in lines:
        if src not in adj:
            adj[src] = set()

        for d in dests:
            if d not in adj:
                adj[d] = set()
            adj[src].add(d)
            adj[d].add(src)

    return adj


def bfs(start, adj):
    """
    Computes the shortest distances from a starting vertex to all reachable
    vertices
    """

    dist = {start: 0}
    queue = deque([start])

    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)

    return dist


def part1(fp: str) -> int:
    """
    Solves Part 1
    """

    adj = parser(fp)

    eccentricities = {
        v: max(bfs(v, adj).values())
        for v in adj
    }

    return min(eccentricities.items(), key=lambda item: item[1])[0]


def part2(fp: str) -> str:
    """
    Solves Part 2
    """

    def find_corner_coordinates(adj: dict[int, set[int]]) \
            -> dict[int, tuple[int, int]]:
        """
        Computes grid coordinates using distances from two opposite corners.
        """

        corners = [v for v in adj if len(adj[v]) == 2]

        corner_pairs = [
            (bfs(a, adj)[b], a, b)
            for a, b in combinations(corners, 2)
        ]

        length, corner_a, corner_b = min(corner_pairs)

        dist_a = bfs(corner_a, adj)
        dist_b = bfs(corner_b, adj)

        points = {}
        for vertex in adj:
            col = (dist_a[vertex] - dist_b[vertex] + length) // 2
            row = dist_a[vertex] - col
            points[vertex] = (row, col)

        return points

    def calculate_transformation(points: dict[int, tuple[int, int]]) \
            -> tuple[np.ndarray, np.ndarray]:
        """
        Computes the transformation between grid coordinates and stabilizer
        coordinates.
        """

        stabilizers = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35)
        }

        (r1, c1), (r2, c2), (r3, c3) = (
            points[i] for i in (1, 2, 3)
        )

        (x1, y1), (x2, y2), (x3, y3) = (
            stabilizers[i] for i in (1, 2, 3)
        )

        matrix = np.array([
            [r2 - r1, c2 - c1],
            [r3 - r1, c3 - c1]
        ])

        bx = np.array([x2 - x1, x3 - x1])
        by = np.array([y2 - y1, y3 - y1])

        transform_x = np.linalg.solve(matrix, bx)
        transform_y = np.linalg.solve(matrix, by)

        return transform_x, transform_y

    def calculate_answer(points: dict[int, tuple[int, int]],
                         transform_x: np.ndarray,
                         transform_y: np.ndarray) -> str:
        """
        Computes the coordinates of vertex 2026.
        """

        stabilizer_x, stabilizer_y = 47, 30

        row_1, col_1 = points[1]
        row_target, col_target = points[2026]

        row_delta = row_target - row_1
        col_delta = col_target - col_1

        rx, cx = transform_x
        ry, cy = transform_y

        answer_x = stabilizer_x + row_delta * rx + col_delta * cx
        answer_y = stabilizer_y + row_delta * ry + col_delta * cy

        return f"{round(answer_x)},{round(answer_y)}"

    adj = parser(fp)

    points = find_corner_coordinates(adj)

    transform_x, transform_y = calculate_transformation(points)

    return calculate_answer(points, transform_x, transform_y)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)

    filepath = sys.argv[1]

    part1_result: int = part1(filepath)
    print(f"Part 1 Result: {part1_result}")

    part2_result: int = part2(filepath)
    print(f"Part 2 Result: {part2_result}")
